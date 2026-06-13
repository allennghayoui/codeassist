from typing import Any, Dict, List, Optional


class RunExerciseSolutionResponseDTO:

    def __init__(self, outcome: str, summary: Dict[str, int],
            failures: List[Dict[str, str]], stdout: str,
            duration_ms: Optional[int]
        ):

        self._outcome = outcome
        self._summary = summary
        self._failures = failures
        self._stdout = stdout
        self._duration_ms = duration_ms


    @property
    def outcome(self):
        """PASSED | FAILED | ERROR | TIMEOUT | MEMORY_EXCEEDED | OUTPUT_LIMIT"""
        return self._outcome


    @property
    def summary(self):
        """{"total", "passed", "failed", "errored"}"""
        return self._summary


    @property
    def failures(self):
        """List of {"test", "message"} for failed/errored tests."""
        return self._failures


    @property
    def stdout(self):
        """The student's own captured stdout (verdict line stripped)."""
        return self._stdout


    @property
    def duration_ms(self) -> Optional[int]:
        return self._duration_ms