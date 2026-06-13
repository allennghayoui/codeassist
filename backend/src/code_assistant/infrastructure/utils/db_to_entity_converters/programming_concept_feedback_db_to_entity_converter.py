# DB Model
from src.code_assistant.infrastructure.db_config import ConceptFeedbackDBModel

# Domain Entity
from src.code_assistant.domain.entities.programming_concept_feedback import \
    ProgrammingConceptFeedback

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class ProgrammingConceptFeedbackDBToEntityConverter(
        IDBToEntityConverter[ConceptFeedbackDBModel, ProgrammingConceptFeedback]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: ConceptFeedbackDBModel) -> ProgrammingConceptFeedback:
        return ProgrammingConceptFeedback(
            exercise_feedback_id=db_model.exercise_feedback_id,
            programming_concept_id=db_model.programming_concept_id,
            difficulty=db_model.difficulty,
            max_difficulty=db_model.max_difficulty
        )