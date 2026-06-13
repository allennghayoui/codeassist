# DB Model
from src.code_assistant.infrastructure.db_config import AccountDBModel

# Domain Entity
from src.code_assistant.domain.entities.account import Account

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter

# DB To Entity Converters
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    institution_db_to_entity_converter import InstitutionDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    education_level_db_to_entity_converter import \
        EducationLevelDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    role_db_to_entity_converter import RoleDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    exercise_solution_db_to_entity_converter import \
        ExerciseSolutionDBToEntityConverter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    chatbot_conversation_db_to_entity_converter import \
        ChatbotConversationDBToEntityConverter



class AccountDBToEntityConverter(
        IDBToEntityConverter[AccountDBModel, Account]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: AccountDBModel) -> Account:
        
        return Account(
            account_id=db_model.account_id,
            first_name=db_model.first_name,
            last_name=db_model.last_name,
            date_of_birth=db_model.date_of_birth,
            email=db_model.email,
            hashed_password=db_model.hashed_password,
            created_at=db_model.created_at,
            password_reset_required=db_model.password_reset_required,
            institution=await InstitutionDBToEntityConverter.db_to_entity(
                await db_model.awaitable_attrs.institution
            ),
            education_level=await EducationLevelDBToEntityConverter.db_to_entity(
                await db_model.awaitable_attrs.education_level
            ),
            role=await RoleDBToEntityConverter.db_to_entity(
                await db_model.awaitable_attrs.role
            ),
            profile_picture_uri=db_model.profile_picture_uri,
            profile_biography=db_model.profile_biography,
            instructor_courses=[
                instructor_course.course_id
                for instructor_course in await db_model.awaitable_attrs.instructor_courses
            ],
            student_courses=[
                student_course.course_id 
                for student_course in await db_model.awaitable_attrs.student_courses
            ],
            exercise_solutions=[
                await ExerciseSolutionDBToEntityConverter.db_to_entity(
                    exercise_solution
                )
                for exercise_solution in await db_model.awaitable_attrs.exercise_solutions
            ],
            chatbot_conversations=[
                await ChatbotConversationDBToEntityConverter.db_to_entity(
                    chatbot_conversation
                )
                for chatbot_conversation in await db_model.awaitable_attrs.chatbot_conversations
            ]
        )