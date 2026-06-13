from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_db_to_entity_converter import ExerciseDBToEntityConverter

# Domain Entities
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.starter_code import StarterCode

# DB Models
from src.code_assistant.infrastructure.db_config import (
    ExerciseDBModel, ProgrammingConceptDBModel, LectureDBModel
)

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class ExerciseRepository(IExerciseRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    @staticmethod
    def _serialize_starter_code(
            starter_code: StarterCode | None
        ) -> dict | None:
        if starter_code is None:
            return None
        return {
            "code": starter_code.code,
            "editableLines": starter_code.editable_lines,
        }

    async def create_exercise(self, exercise: Exercise) -> Exercise:
        try:
            programming_concepts_to_insert = []
            for programming_concept in exercise.programming_concepts:
                existing_concept = (await self._db.execute(
                    select(ProgrammingConceptDBModel).filter_by(
                        name=programming_concept.name,
                        institution_id=programming_concept.institution_id
                    )
                )).scalar_one_or_none()

                if existing_concept is not None:
                    programming_concepts_to_insert.append(existing_concept)
                else:
                    programming_concepts_to_insert.append(
                        ProgrammingConceptDBModel(
                            name=programming_concept.name,
                            institution_id=programming_concept.institution_id
                        )
                    )

            lecture_prerequisites_to_insert = []
            for lecture_id in exercise.lecture_prerequisites_ids:
                existing_lecture = (await self._db.execute(
                    select(LectureDBModel).filter_by(lecture_id=lecture_id)
                )).scalar_one_or_none()

                if existing_lecture is None:
                    raise NoRecordFound(f"Lecture {lecture_id} not found.")
                lecture_prerequisites_to_insert.append(existing_lecture)

            exercise_prerequisites_to_insert = []
            for exercise_id in exercise.exercise_prerequisites_ids:
                existing_exercise = (await self._db.execute(
                    select(ExerciseDBModel).filter_by(exercise_id=exercise_id)
                )).scalar_one_or_none()

                if existing_exercise is None:
                    raise NoRecordFound(f"Exercise {exercise_id} not found.")
                exercise_prerequisites_to_insert.append(existing_exercise)

            new_exercise = ExerciseDBModel(
                course_id=exercise.course_id,
                exercise_given=exercise.exercise_given,
                title=exercise.title,
                programming_language=exercise.programming_language,
                unit_tests=exercise.unit_tests,
                proposed_solution=exercise.proposed_solution,
                created_at=exercise.created_at,
                deadline=exercise.deadline,
                max_grade=exercise.max_grade,
                starter_code=self._serialize_starter_code(exercise.starter_code),
                difficulty_level_id=exercise.difficulty_level_id,
                simulator_id=exercise.simulator_id,
            )
            new_exercise.programming_concepts = programming_concepts_to_insert
            new_exercise.exercise_prerequisites = exercise_prerequisites_to_insert
            new_exercise.lecture_prerequisites = lecture_prerequisites_to_insert

            self._db.add(new_exercise)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ExerciseDBToEntityConverter.db_to_entity(new_exercise)

    async def find_one_exercise(self, exercise_id: int) -> Optional[Exercise]:
        exercise = (await self._db.execute(
            select(ExerciseDBModel).filter_by(exercise_id=exercise_id)
        )).scalar_one_or_none()

        if exercise is None:
            raise NoRecordFound("Exercise not found.")

        return await ExerciseDBToEntityConverter.db_to_entity(exercise)

    async def find_all_exercises(self, target_course_id: int) -> List[Exercise]:
        exercises_db = (await self._db.execute(
            select(ExerciseDBModel).filter_by(course_id=target_course_id)
        )).scalars().all()

        exercises = []
        for exercise_db in exercises_db:
            exercises.append(
                await ExerciseDBToEntityConverter.db_to_entity(exercise_db)
            )
        return exercises

    async def update_exercise(self, exercise: Exercise) -> Exercise:
        try:
            programming_concepts = []
            for programming_concept in exercise.programming_concepts:
                existing_concept = (await self._db.execute(
                    select(ProgrammingConceptDBModel).filter_by(
                        name=programming_concept.name,
                        institution_id=programming_concept.institution_id
                    )
                )).scalar_one_or_none()

                if existing_concept is not None:
                    programming_concepts.append(existing_concept)
                else:
                    programming_concepts.append(
                        ProgrammingConceptDBModel(
                            name=programming_concept.name,
                            institution_id=programming_concept.institution_id
                        )
                    )

            updated_lecture_prerequisites = []
            for lecture_id in exercise.lecture_prerequisites_ids:
                existing_lecture = (await self._db.execute(
                    select(LectureDBModel).filter_by(lecture_id=lecture_id)
                )).scalar_one_or_none()

                if existing_lecture is None:
                    raise NoRecordFound(f"Lecture {lecture_id} not found.")
                updated_lecture_prerequisites.append(existing_lecture)

            updated_exercise_prerequisites = []
            for exercise_id in exercise.exercise_prerequisites_ids:
                existing_exercise = (await self._db.execute(
                    select(ExerciseDBModel).filter_by(exercise_id=exercise_id)
                )).scalar_one_or_none()

                if existing_exercise is None:
                    raise NoRecordFound(f"Exercise {exercise_id} not found.")
                updated_exercise_prerequisites.append(existing_exercise)

            existing_exercise = (await self._db.execute(
                select(ExerciseDBModel).filter_by(exercise_id=exercise.exercise_id)
            )).scalar_one_or_none()

            if existing_exercise is None:
                raise NoRecordFound("Exercise not found.")

            await existing_exercise.awaitable_attrs.programming_concepts
            await existing_exercise.awaitable_attrs.lecture_prerequisites
            await existing_exercise.awaitable_attrs.exercise_prerequisites

            existing_exercise.title = exercise.title
            existing_exercise.programming_language = exercise.programming_language
            existing_exercise.exercise_given = exercise.exercise_given
            existing_exercise.starter_code = self._serialize_starter_code(exercise.starter_code)
            existing_exercise.unit_tests = exercise.unit_tests
            existing_exercise.proposed_solution = exercise.proposed_solution
            existing_exercise.max_grade = exercise.max_grade
            existing_exercise.created_at = exercise.created_at
            existing_exercise.deadline = exercise.deadline
            existing_exercise.difficulty_level_id = exercise.difficulty_level_id
            existing_exercise.simulator_id = exercise.simulator_id
            existing_exercise.programming_concepts = programming_concepts
            existing_exercise.lecture_prerequisites = updated_lecture_prerequisites
            existing_exercise.exercise_prerequisites = updated_exercise_prerequisites

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ExerciseDBToEntityConverter.db_to_entity(existing_exercise)

    async def delete_exercise(self, exercise_id: int) -> int | None:
        try:
            exercise = (await self._db.execute(
                select(ExerciseDBModel).filter_by(exercise_id=exercise_id)
            )).scalar_one_or_none()

            if exercise is None:
                return None

            await self._db.delete(exercise)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return exercise_id