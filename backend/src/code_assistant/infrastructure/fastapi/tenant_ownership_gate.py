from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.infrastructure.db_config import (
    CourseDBModel, ExerciseDBModel, LectureDBModel, ExerciseSolutionDBModel,
)
from src.code_assistant.domain.exceptions import NoRecordFound


class TenantOwnershipGate:

    @staticmethod
    async def assert_course_owned(
            db: AsyncSession, course_id: int, institution_id: int | str
        ) -> None:
        result = await db.execute(
            select(CourseDBModel.course_id).where(
                CourseDBModel.course_id == course_id,
                CourseDBModel.institution_id == int(institution_id),
            )
        )
        if result.first() is None:
            raise NoRecordFound("Record not found.")

    @staticmethod
    async def assert_exercise_owned(
            db: AsyncSession, exercise_id: int, institution_id: int | str
        ) -> None:
        result = await db.execute(
            select(ExerciseDBModel.exercise_id).join(
                CourseDBModel,
                ExerciseDBModel.course_id == CourseDBModel.course_id,
            ).where(
                ExerciseDBModel.exercise_id == exercise_id,
                CourseDBModel.institution_id == int(institution_id),
            )
        )
        if result.first() is None:
            raise NoRecordFound("Record not found.")

    @staticmethod
    async def assert_lecture_owned(
            db: AsyncSession, lecture_id: int, institution_id: int | str
        ) -> None:
        result = await db.execute(
            select(LectureDBModel.lecture_id).join(
                CourseDBModel,
                LectureDBModel.course_id == CourseDBModel.course_id,
            ).where(
                LectureDBModel.lecture_id == lecture_id,
                CourseDBModel.institution_id == int(institution_id),
            )
        )
        if result.first() is None:
            raise NoRecordFound("Record not found.")

    @staticmethod
    async def assert_exercise_solution_owned(
            db: AsyncSession, exercise_solution_id: int, institution_id: int | str
        ) -> None:
        result = await db.execute(
            select(ExerciseSolutionDBModel.exercise_solution_id).join(
                ExerciseDBModel,
                ExerciseSolutionDBModel.exercise_id == ExerciseDBModel.exercise_id,
            ).join(
                CourseDBModel,
                ExerciseDBModel.course_id == CourseDBModel.course_id,
            ).where(
                ExerciseSolutionDBModel.exercise_solution_id == exercise_solution_id,
                CourseDBModel.institution_id == int(institution_id),
            )
        )
        if result.first() is None:
            raise NoRecordFound("Record not found.")
