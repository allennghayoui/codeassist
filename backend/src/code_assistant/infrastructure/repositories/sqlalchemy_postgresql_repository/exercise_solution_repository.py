from typing import Optional, List
from datetime import datetime
from sqlalchemy import asc, desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_solution_repository_interface import IExerciseSolutionRepository

# Domain Entities
from src.code_assistant.domain.entities.account import Account
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.exercise_solution import \
    ExerciseSolution
from src.code_assistant.domain.entities.exercise_status import ExerciseStatus

# DB Models
from src.code_assistant.infrastructure.db_config import (
    ExerciseSolutionDBModel
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_solution_db_to_entity_converter import \
        ExerciseSolutionDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


_SORTABLE_COLUMNS = {
    "STUDENT_NAME":     ExerciseSolutionDBModel.student_name,
    "SUBMITTED_ON":     ExerciseSolutionDBModel.submitted_on,
    "CURRENT_GRADE":    ExerciseSolutionDBModel.current_grade,
    "EXERCISE_STATUS":  ExerciseSolutionDBModel.exercise_status,
}

_DEFAULT_SORT_COLUMN = ExerciseSolutionDBModel.submitted_on
_DEFAULT_SORT_DIRECTION = desc


def _resolve_order_by(sort_id: str | None, sort_direction: str | None):
    column = _SORTABLE_COLUMNS.get(
        (sort_id or "").upper(), _DEFAULT_SORT_COLUMN
    )
    direction = {"ASC": asc, "DESC": desc}.get(
        (sort_direction or "").upper(), _DEFAULT_SORT_DIRECTION
    )
    return direction(column)


class ExerciseSolutionRepository(IExerciseSolutionRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def submit_exercise_solution(self, exercise_solution_content: str,
            exercise_status: ExerciseStatus, student: Account, exercise: Exercise,
            submitted_on: datetime
        ) -> ExerciseSolution:

        try:
            student_name = f"{student.first_name} {student.last_name}"

            max_attempt_result = await self._db.execute(
                select(func.coalesce(func.max(
                    ExerciseSolutionDBModel.attempt_number
                ), 0)).filter(
                    ExerciseSolutionDBModel.student_id == student.account_id,
                    ExerciseSolutionDBModel.exercise_id == exercise.exercise_id,
                )
            )
            next_attempt_number = max_attempt_result.scalar_one() + 1

            exercise_solution = ExerciseSolutionDBModel(
                student_name=student_name,
                solution_content=exercise_solution_content,
                submitted_on=submitted_on,
                exercise_status=exercise_status,
                student_id=student.account_id,
                exercise_id=exercise.exercise_id,
                attempt_number=next_attempt_number,
            )

            self._db.add(exercise_solution)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ExerciseSolutionDBToEntityConverter.db_to_entity(
                exercise_solution
            )

    async def find_one_exercise_solution_by_student_and_exercise(
            self, exercise_id: int, student_id: int
        ) -> ExerciseSolution:

        exercise_solution = (await self._db.execute(
            select(ExerciseSolutionDBModel).filter_by(
                exercise_id=exercise_id, student_id=student_id
            ).order_by(
                ExerciseSolutionDBModel.submitted_on.desc()
            ).limit(1)
        )).scalar_one_or_none()

        if exercise_solution is None:
            raise NoRecordFound("Exercise solution not found.")

        return await ExerciseSolutionDBToEntityConverter.db_to_entity(
            exercise_solution
        )

    async def find_one_exercise_solution_by_id(self, exercise_solution_id: int
        ) -> ExerciseSolution:

        exercise_solution = (await self._db.execute(
            select(ExerciseSolutionDBModel).filter_by(
                exercise_solution_id=exercise_solution_id
            )
        )).scalar_one_or_none()

        if exercise_solution is None:
            raise NoRecordFound("Exercise solution not found.")

        return await ExerciseSolutionDBToEntityConverter.db_to_entity(
            exercise_solution
        )

    async def find_all_exercise_solution(
            self,
            exercise_id: int,
            page: int,
            exercise_solutions_per_page: int,
            sort_id: str | None,
            sort_direction: str | None,
            filter_constraint: List[str] | None,
        ) -> tuple[List[ExerciseSolution], int]:

        order_by_clause = _resolve_order_by(sort_id, sort_direction)

        base_filter = [ExerciseSolutionDBModel.exercise_id == exercise_id]
        if filter_constraint is not None:
            base_filter.append(
                ExerciseSolutionDBModel.exercise_status.in_(filter_constraint)
            )

        query = select(ExerciseSolutionDBModel).filter(
            *base_filter
        ).order_by(order_by_clause).limit(
            exercise_solutions_per_page
        ).offset((page - 1) * exercise_solutions_per_page)

        count_query = select(
            func.count()
        ).select_from(ExerciseSolutionDBModel).filter(*base_filter)

        exercise_solutions_db = (await self._db.execute(query)).scalars().all()
        exercise_solutions_count = (await self._db.execute(count_query)).scalar_one()

        paginated_exercise_solutions: List[ExerciseSolution] = []
        for exercise_solution_db in exercise_solutions_db:
            paginated_exercise_solutions.append(
                await ExerciseSolutionDBToEntityConverter.db_to_entity(
                    exercise_solution_db
                )
            )

        return paginated_exercise_solutions, exercise_solutions_count

    async def update_exercise_solution(
            self, exercise_solution: ExerciseSolution
        ) -> ExerciseSolution:

        try:
            existing_exercise_solution = (await self._db.execute(
                select(ExerciseSolutionDBModel).filter_by(
                    exercise_solution_id=exercise_solution.exercise_solution_id
                )
            )).scalar_one_or_none()

            if existing_exercise_solution is None:
                raise NoRecordFound("Exercise solution not found.")

            existing_exercise_solution.exercise_status = exercise_solution.exercise_status
            existing_exercise_solution.current_grade = exercise_solution.current_grade
            existing_exercise_solution.max_grade = exercise_solution.max_grade
            existing_exercise_solution.instructor_comments = exercise_solution.instructor_comments

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ExerciseSolutionDBToEntityConverter.db_to_entity(
                existing_exercise_solution
            )