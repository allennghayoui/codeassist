# DB Model
from src.code_assistant.infrastructure.db_config import CourseDBModel

# Domain Entity
from src.code_assistant.domain.entities.course import Course

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter

# DB To Entity Converters
from src.code_assistant.infrastructure.utils.db_to_entity_converters import \
    account_db_to_entity_converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    lecture_db_to_entity_converter import LectureDBToEntityConverter


class CourseDBToEntityConverter(
        IDBToEntityConverter[CourseDBModel, Course]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: CourseDBModel) -> Course:
        from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
            exercise_db_to_entity_converter import ExerciseDBToEntityConverter
        
        return Course(
            course_id=db_model.course_id,
            title=db_model.title,
            description=db_model.description,
            created_at=db_model.created_at,
            instructor=await account_db_to_entity_converter.
                AccountDBToEntityConverter.db_to_entity(
                await db_model.awaitable_attrs.instructor
            ),
            students=[
                await account_db_to_entity_converter.
                    AccountDBToEntityConverter.db_to_entity(student)
                for student in await db_model.awaitable_attrs.students
            ],
            lectures=[
                await LectureDBToEntityConverter.db_to_entity(lecture)
                for lecture in await db_model.awaitable_attrs.lectures
            ],
            exercises=[
                await ExerciseDBToEntityConverter.db_to_entity(exercise)
                for exercise in await db_model.awaitable_attrs.exercises
            ]
        )