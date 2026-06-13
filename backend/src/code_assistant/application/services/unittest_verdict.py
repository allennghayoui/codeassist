from __future__ import annotations

import base64
import json
from typing import Any, Dict, Optional, Tuple

SENTINEL = "###CODEASSIST_VERDICT###"


_HARNESS_TEMPLATE = '''import base64, json, sys, traceback, unittest

_SENTINEL = "__SENTINEL__"
_SOLUTION = base64.b64decode("__SOLUTION_B64__").decode("utf-8")

_collected = {}
_ns = {"__name__": "__main__"}


def _format_exc(err):
    exc_type, exc_value, _ = err
    return "".join(traceback.format_exception_only(exc_type, exc_value)).strip()


class _Collector(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.records = []

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.records.append({"test": str(test), "message": _format_exc(err)})

    def addError(self, test, err):
        super().addError(test, err)
        self.records.append({"test": str(test), "message": _format_exc(err)})


def _run_suite():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for obj in list(_ns.values()):
        if isinstance(obj, type) and issubclass(obj, unittest.TestCase) \\
                and obj is not unittest.TestCase:
            suite.addTests(loader.loadTestsFromTestCase(obj))
    result = _Collector()
    suite.run(result)
    _collected["result"] = result


def _emit(verdict):
    sys.stdout.flush()
    print(_SENTINEL + json.dumps(verdict))
    sys.stdout.flush()


# Intercept unittest.main() so exercises that call it are collected, not exited.
unittest.main = lambda *args, **kwargs: _run_suite()

try:
    exec(compile(_SOLUTION, "solution.py", "exec"), _ns)
    if "result" not in _collected:          # exercise did not call unittest.main()
        _run_suite()
    _r = _collected["result"]
    _emit({
        "outcome": "PASSED" if _r.wasSuccessful() else "FAILED",
        "total": _r.testsRun,
        "failed": len(_r.failures),
        "errored": len(_r.errors),
        "failures": _r.records,
    })
except BaseException as _exc:               # syntax / import / pre-test failure
    _emit({
        "outcome": "ERROR",
        "total": 0, "failed": 0, "errored": 1,
        "failures": [{
            "test": "<module>",
            "message": "".join(
                traceback.format_exception_only(type(_exc), _exc)
            ).strip(),
        }],
    })
'''


def build_harness(solution_source: str) -> str:
    """Return a self-contained harness program that runs `solution_source`
    (student code + unit tests) and prints a sentinel-delimited JSON verdict."""
    b64 = base64.b64encode(solution_source.encode("utf-8")).decode("ascii")
    return (
        _HARNESS_TEMPLATE
        .replace("__SENTINEL__", SENTINEL)
        .replace("__SOLUTION_B64__", b64)
    )


def _empty_summary() -> Dict[str, int]:
    return {"total": 0, "passed": 0, "failed": 0, "errored": 0}


def _terminal(outcome: str, stdout: str, duration: Any) -> Dict[str, Any]:
    return {
        "outcome": outcome,
        "summary": _empty_summary(),
        "failures": [],
        "stdout": stdout,
        "durationMs": duration,
    }


def _split_verdict(stdout: str) -> Tuple[str, Optional[Dict[str, Any]]]:
    """Split runner stdout into (student_stdout, verdict|None). Uses the LAST
    sentinel so a student printing the sentinel string can't spoof the verdict."""
    index = stdout.rfind(SENTINEL)
    if index == -1:
        return stdout, None
    before = stdout[:index]
    after = stdout[index + len(SENTINEL):]
    first_line = after.splitlines()[0] if after.splitlines() else after
    try:
        return before.rstrip("\n"), json.loads(first_line)
    except json.JSONDecodeError:
        return stdout, None


def parse_verdict(exec_result: Dict[str, Any]) -> Dict[str, Any]:
    """Map a runner execution result into a structured test verdict."""
    status = exec_result.get("status")
    stdout_raw = exec_result.get("stdout") or ""
    duration = exec_result.get("wall_time_ms")

    # Runner-level terminal states preempt any verdict the harness might emit.
    if status == "TIMEOUT":
        return _terminal("TIMEOUT", stdout_raw, duration)
    if status == "OOM":
        return _terminal("MEMORY_EXCEEDED", stdout_raw, duration)
    if status == "INTERNAL_ERROR":
        return _terminal("ERROR", stdout_raw, duration)

    student_stdout, verdict = _split_verdict(stdout_raw)
    if verdict is None:
        # Harness never emitted (e.g., output truncated, or a crash before emit).
        outcome = "OUTPUT_LIMIT" if status == "OUTPUT_LIMIT" else "ERROR"
        return _terminal(outcome, student_stdout, duration)

    total = int(verdict.get("total", 0) or 0)
    failed = int(verdict.get("failed", 0) or 0)
    errored = int(verdict.get("errored", 0) or 0)
    return {
        "outcome": verdict.get("outcome", "ERROR"),
        "summary": {
            "total": total,
            "passed": max(total - failed - errored, 0),
            "failed": failed,
            "errored": errored,
        },
        "failures": verdict.get("failures", []),
        "stdout": student_stdout,
        "durationMs": duration,
    }
