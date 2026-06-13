# DB Model
from src.code_assistant.infrastructure.db_config import ExerciseFeedbackDBModel

# Domain Entity
from src.code_assistant.domain.entities.exercise_feedback\
    import ExerciseFeedback

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    programming_concept_feedback_db_to_entity_converter import \
        ProgrammingConceptFeedbackDBToEntityConverter


class ExerciseFeedbackDBToEntityConverter(
        IDBToEntityConverter[ExerciseFeedbackDBModel, ExerciseFeedback]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: ExerciseFeedbackDBModel) -> ExerciseFeedback:
        return ExerciseFeedback(
            exercise_feedback_id=db_model.exercise_feedback_id,
            exercise_feedback_comment=db_model.feedback_comment,
            programming_concept_feedbacks=[
                await ProgrammingConceptFeedbackDBToEntityConverter.db_to_entity(
                    concept_feedback
                ) for concept_feedback in await db_model.awaitable_attrs.programming_concept_feedbacks
            ]
        )