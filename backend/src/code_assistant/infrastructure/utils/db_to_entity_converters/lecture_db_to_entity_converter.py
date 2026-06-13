# DB Model
from src.code_assistant.infrastructure.db_config import LectureDBModel

# Domain Entity
from src.code_assistant.domain.entities.lecture import Lecture

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class LectureDBToEntityConverter(
        IDBToEntityConverter[LectureDBModel, Lecture]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: LectureDBModel) -> Lecture:
        return Lecture(
            lecture_id=db_model.lecture_id,
            name = db_model.name,
            lecture_slides_uri=db_model.lecture_slides_uri
        )