from __future__ import annotations

import subprocess
import sys
import tempfile
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.code_assistant.application.services.unittest_verdict import (  # noqa: E402
    build_harness, parse_verdict, SENTINEL,
)

CORRECT = (
    "class ExerciseSolution:\n"
    "    def greet_user_with_name(self, name):\n"
    "        return 'Hello ' + name + ' nice to meet you.'\n"
)
WRONG = (
    "class ExerciseSolution:\n"
    "    def greet_user_with_name(self, name):\n"
    "        return 'nope'\n"
)
TESTS_WITH_MAIN = (
    "import unittest\n"
    "class T(unittest.TestCase):\n"
    "    def test_greeting(self):\n"
    "        self.assertEqual(ExerciseSolution().greet_user_with_name('Allen'),"
    " 'Hello Allen nice to meet you.')\n"
    "unittest.main()\n"
)
TESTS_NO_MAIN = (
    "import unittest\n"
    "class T(unittest.TestCase):\n"
    "    def test_greeting(self):\n"
    "        self.assertEqual(ExerciseSolution().greet_user_with_name('Allen'),"
    " 'Hello Allen nice to meet you.')\n"
)


def _run_harness(solution_source: str) -> dict:
    harness = build_harness(solution_source)
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(harness)
        path = f.name
    try:
        proc = subprocess.run(
            [sys.executable, path], capture_output=True, text=True, timeout=15
        )
        return {"status": "OK" if proc.returncode == 0 else "RUNTIME_ERROR",
                "exit_code": proc.returncode, "stdout": proc.stdout,
                "stderr": proc.stderr, "wall_time_ms": 1}
    finally:
        os.unlink(path)


def test_correct_solution_passes():
    v = parse_verdict(_run_harness(CORRECT + "\n" + TESTS_WITH_MAIN))
    assert v["outcome"] == "PASSED", v
    assert v["summary"] == {"total": 1, "passed": 1, "failed": 0, "errored": 0}, v
    assert v["failures"] == [], v


def test_wrong_solution_fails_with_message():
    v = parse_verdict(_run_harness(WRONG + "\n" + TESTS_WITH_MAIN))
    assert v["outcome"] == "FAILED", v
    assert v["summary"]["failed"] == 1, v
    assert "AssertionError" in v["failures"][0]["message"], v


def test_tests_without_main_are_discovered():
    v = parse_verdict(_run_harness(CORRECT + "\n" + TESTS_NO_MAIN))
    assert v["outcome"] == "PASSED", v
    assert v["summary"]["total"] == 1, v


def test_syntax_error_is_error_not_failure():
    v = parse_verdict(_run_harness("def broken(:\n    pass\n"))
    assert v["outcome"] == "ERROR", v
    assert v["summary"]["errored"] >= 1 or v["summary"]["total"] == 0, v


def test_student_stdout_preserved_and_verdict_stripped():
    sol = "print('student says hi')\n" + CORRECT + "\n" + TESTS_WITH_MAIN
    v = parse_verdict(_run_harness(sol))
    assert v["outcome"] == "PASSED", v
    assert "student says hi" in v["stdout"], v
    assert SENTINEL not in v["stdout"], v  # verdict line stripped


def test_parse_timeout_status():
    v = parse_verdict({"status": "TIMEOUT", "stdout": "", "wall_time_ms": 10000})
    assert v["outcome"] == "TIMEOUT", v


def test_parse_oom_status():
    v = parse_verdict({"status": "OOM", "stdout": "", "wall_time_ms": 50})
    assert v["outcome"] == "MEMORY_EXCEEDED", v


def test_parse_no_verdict_is_error():
    v = parse_verdict({"status": "OK", "stdout": "no sentinel here", "wall_time_ms": 5})
    assert v["outcome"] == "ERROR", v


_TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]

if __name__ == "__main__":
    failures = 0
    for t in _TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            failures += 1
            print(f"FAIL  {t.__name__}: {e}")
        except Exception as e:  # noqa: BLE001
            failures += 1
            print(f"ERROR {t.__name__}: {e!r}")
    print(f"\n{len(_TESTS) - failures}/{len(_TESTS)} passed")
    sys.exit(1 if failures else 0)
