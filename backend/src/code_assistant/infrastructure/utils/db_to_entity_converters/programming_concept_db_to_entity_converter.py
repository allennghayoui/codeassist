# DB Model
from src.code_assistant.infrastructure.db_config import ProgrammingConceptDBModel

# Domain Entity
from src.code_assistant.domain.entities.programming_concept_feedback import\
    ProgrammingConceptFeedback
from src.code_assistant.domain.entities.programming_concept import ProgrammingConcept

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class ProgrammingConceptDBToEntityConverter(
        IDBToEntityConverter[ProgrammingConceptDBModel, ProgrammingConcept]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: ProgrammingConceptDBModel) -> ProgrammingConcept:
        
        return ProgrammingConcept(
            programming_concept_id=db_model.programming_concept_id,
            name=db_model.name,
            institution_id=db_model.institution_id,
            programming_concept_feedbacks=[
                    ProgrammingConceptFeedback(
                        programming_concept_id=concept_feedback.programming_concept_id,
                        exercise_feedback_id=concept_feedback.exercise_feedback_id,
                        difficulty=concept_feedback.difficulty,
                        max_difficulty=concept_feedback.max_difficulty
                ) for concept_feedback in await db_model.awaitable_attrs.concept_feedbacks
            ]
        )