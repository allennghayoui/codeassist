from datetime import date, datetime

from src.code_assistant.domain.entities.exercise_status import ExerciseStatus

from src.code_assistant.domain.exceptions import (
    ExerciseSolutionGradeValueOutOfRange, ExerciseSolutionMaxGradeOutOfRange,
    MissingInformation
)


class ExerciseSolution:

    def __init__(self, exercise_solution_id: int, student_id: int,
            exercise_id: int, student_name: str, exercise_solution_content: str,
            submitted_on: date | datetime, exercise_status: ExerciseStatus,
            attempt_number: int,
            current_grade: float | None = None, max_grade: float | None = None,
            instructor_comments: str | None = None
        ):

        missing = [
            name for name, value in (
                ("exercise_solution_id", exercise_solution_id),
                ("student_id", student_id),
                ("exercise_id", exercise_id),
                ("student_name", student_name),
                ("exercise_solution_content", exercise_solution_content),
                ("submitted_on", submitted_on),
                ("exercise_status", exercise_status),
                ("attempt_number", attempt_number),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "ExerciseSolution missing required field(s): "
                + ", ".join(missing)
            )

        if max_grade is not None:
            self._validate_max_grade(max_grade)

        if current_grade is not None and max_grade is not None:
            self._validate_current_grade(current_grade, max_grade)

        self._exercise_solution_id = exercise_solution_id
        self._exercise_id = exercise_id
        self._student_id = student_id
        self._student_name = student_name
        self._submitted_on = submitted_on
        self._current_grade = current_grade
        self._max_grade = max_grade
        self._exercise_solution_content = exercise_solution_content
        self._instructor_comments = instructor_comments
        self._exercise_status = exercise_status
        self._attempt_number = attempt_number


    def grade(self, grade: float, max_grade: float,
            instructor_comments: str | None = None) -> None:

        self._validate_max_grade(max_grade)
        self._validate_current_grade(grade, max_grade)
        self._max_grade = max_grade
        self._current_grade = grade
        self._instructor_comments = instructor_comments
        self._exercise_status = ExerciseStatus.GRADED


    @property
    def is_graded(self) -> bool:
        return self._exercise_status is ExerciseStatus.GRADED


    @property
    def is_submitted(self) -> bool:
        return self._exercise_status is ExerciseStatus.SUBMITTED


    @property
    def exercise_solution_id(self) -> int:
        return self._exercise_solution_id


    @property
    def exercise_id(self) -> int:
        return self._exercise_id


    @property
    def student_id(self) -> int:
        return self._student_id


    @property
    def student_name(self) -> str:
        return self._student_name
    @student_name.setter
    def student_name(self, new_student_name: str):
        self._student_name = new_student_name


    @property
    def submitted_on(self) -> date | datetime:
        return self._submitted_on
    @submitted_on.setter
    def submitted_on(self, new_submission_date: date | datetime):
        self._submitted_on = new_submission_date


    @property
    def exercise_solution_content(self) -> str:
        return self._exercise_solution_content
    @exercise_solution_content.setter
    def exercise_solution_content(self, new_exercise_solution_content: str):
        self._exercise_solution_content = new_exercise_solution_content


    @property
    def current_grade(self) -> float | None:
        return self._current_grade


    @property
    def max_grade(self) -> float | None:
        return self._max_grade


    @property
    def instructor_comments(self) -> str | None:
        return self._instructor_comments
    @instructor_comments.setter
    def instructor_comments(self, new_instructor_comments: str):
        self._instructor_comments = new_instructor_comments


    @property
    def exercise_status(self) -> ExerciseStatus:
        return self._exercise_status


    @property
    def attempt_number(self) -> int:
        return self._attempt_number


    def _validate_max_grade(self, max_grade: float) -> None:
        if max_grade <= 0:
            raise ExerciseSolutionMaxGradeOutOfRange(max_grade)


    def _validate_current_grade(self, current_grade: float,
            max_grade: float) -> None:
        if current_grade < 0 or current_grade > max_grade:
            raise ExerciseSolutionGradeValueOutOfRange(current_grade)
