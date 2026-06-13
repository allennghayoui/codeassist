from typing import List

from sqlalchemy import select
from sqlalchemy.sql import func
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_feedback_repository_interface import IExerciseFeedbackRepository

# Domain Entities
from src.code_assistant.domain.entities.exercise_feedback_summary import \
    ExerciseFeedbackSummary
from src.code_assistant.domain.entities.programming_concept_difficulty_average \
    import ProgrammingConceptDifficultyAverage
from src.code_assistant.domain.entities.exercise_feedback import ExerciseFeedback
from src.code_assistant.domain.entities.programming_concept_feedback import \
    ProgrammingConceptFeedback
from src.code_assistant.application.dtos.requests.exercise_feedback_request_dtos.submit_exercise_feedback_request_dto import ProgrammingConceptFeedbackInput

# DB Models
from src.code_assistant.infrastructure.db_config import (
    ExerciseFeedbackDBModel, ConceptFeedbackDBModel, ProgrammingConceptDBModel
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_feedback_db_to_entity_converter import ExerciseFeedbackDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


# concept_difficulty_domain constrains difficulty to 0..5, so the rating scale
# max stamped on each stored concept feedback is 5.
_MAX_CONCEPT_DIFFICULTY = 5


class ExerciseFeedbackRepository(IExerciseFeedbackRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def create_exercise_feedback(self,
            exercise_id: int,
            student_id: int,
            exercise_feedback_comment: str,
            programming_concept_feedbacks: List[ProgrammingConceptFeedbackInput],
        ) -> ExerciseFeedback:

        try:
            concept_ids = [
                feedback.programming_concept_id
                for feedback in programming_concept_feedbacks
            ]
            name_rows = await self._db.execute(
                select(
                    ProgrammingConceptDBModel.programming_concept_id,
                    ProgrammingConceptDBModel.name,
                ).where(
                    ProgrammingConceptDBModel.programming_concept_id.in_(concept_ids)
                )
            )
            concept_names = {
                row.programming_concept_id: row.name for row in name_rows
            }

            missing_ids = set(concept_ids) - set(concept_names)
            if missing_ids:
                raise NoRecordFound(
                    f"Programming concept(s) not found: {sorted(missing_ids)}"
                )

            exercise_feedback = ExerciseFeedbackDBModel(
                exercise_id=exercise_id,
                student_id=student_id,
                feedback_comment=exercise_feedback_comment,
                programming_concept_feedbacks=[
                    ConceptFeedbackDBModel(
                        programming_concept_id=feedback.programming_concept_id,
                        programming_concept_name=concept_names[
                            feedback.programming_concept_id
                        ],
                        max_difficulty=_MAX_CONCEPT_DIFFICULTY,
                        difficulty=feedback.difficulty,
                    )
                    for feedback in programming_concept_feedbacks
                ]
            )

            self._db.add(exercise_feedback)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ExerciseFeedbackDBToEntityConverter.db_to_entity(
                exercise_feedback
            )

    async def get_exercise_feedback_summary(self, exercise_id: int) -> ExerciseFeedbackSummary:

        results = await self._db.execute(
            select(
                ProgrammingConceptDBModel.name.label("programming_concept_name"),
                ConceptFeedbackDBModel.max_difficulty,
                func.avg(ConceptFeedbackDBModel.difficulty).label("difficulty_average")
            ).select_from(
                ExerciseFeedbackDBModel
            ).join(
                ConceptFeedbackDBModel, isouter=True
            ).join(
                ProgrammingConceptDBModel, isouter=True
            ).filter(
                ExerciseFeedbackDBModel.exercise_id == exercise_id
            ).group_by(
                ProgrammingConceptDBModel.name,
                ConceptFeedbackDBModel.max_difficulty
            ).order_by(func.avg(ConceptFeedbackDBModel.difficulty).desc())
        )

        concept_difficulty_averages_db = results.all()

        concept_difficulty_averages = []
        for row in concept_difficulty_averages_db:
            row_dict = row._asdict()
            concept_difficulty_averages.append(
                ProgrammingConceptDifficultyAverage(
                    programming_concept_name=row_dict["programming_concept_name"],
                    difficulty_average=row_dict["difficulty_average"],
                    max_difficulty=row_dict["max_difficulty"],
                )
            )

        return ExerciseFeedbackSummary(
            programming_concept_difficulty_averages=concept_difficulty_averages
        )