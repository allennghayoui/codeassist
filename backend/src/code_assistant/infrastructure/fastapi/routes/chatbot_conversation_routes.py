from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos import (
        find_one_chatbot_conversation_request_dto,
        update_chatbot_conversation_request_dto,
        delete_chatbot_conversation_request_dto,
        ask_for_hint_request_dto,
    )
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    get_institution_ai_config_request_dto import \
        GetInstitutionAIConfigRequestDTO

# Usecases
from src.code_assistant.application.usecases.chatbot_conversation_usecases \
    import (
        find_one_chatbot_conversation_usecase,
        update_chatbot_conversation_usecase,
        delete_chatbot_conversation_usecase,
        ask_for_hint_usecase,
    )
from src.code_assistant.application.usecases.institution_usecases.\
    get_institution_ai_config_usecase import GetInstitutionAIConfigUsecase

# Repositories
from src.code_assistant.infrastructure.repositories.sqlalchemy_postgresql_repository.\
    chatbot_conversation_repository import ChatbotConversationRepository
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.exercise_repository import ExerciseRepository
from src.code_assistant.infrastructure.repositories.sqlalchemy_postgresql_repository.\
    institution_ai_config_repository import InstitutionAIConfigRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.chatbot_conversation import (
    ChatbotConversationResponse, ChatbotConversationDeletedResponse, TutorAvailabilityResponse
)

# AI
from src.code_assistant.infrastructure.ai.model_resolver import ModelResolver
from src.code_assistant.infrastructure.ai.pydantic_ai_tutor import PydanticAITutor
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import \
    ChatbotConversationRequest

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized, AINotConfigured,
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_ownership_gate import \
    TenantOwnershipGate


router = APIRouter()


_AI_NOT_CONFIGURED_DETAIL = (
    "The AI tutor has not been set up for your institution yet."
)


@router.get("", response_model=ChatbotConversationResponse)
async def find_one_chatbot_conversation(
        targetExerciseId: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.REQUEST_HINT not in user_permissions:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = find_one_chatbot_conversation_usecase.\
            FindOneChatbotConversationUsecase(ChatbotConversationRepository(db))

        request_dto = find_one_chatbot_conversation_request_dto.\
            FindOneChatbotConversationRequestDTO(
                exercise_id=targetExerciseId,
                student_id=current_user['accountId'],
            )

        response_dto = await usecase.execute(request_dto)
        return ChatbotConversationResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/availability", response_model=TutorAvailabilityResponse)
async def get_tutor_availability(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.REQUEST_HINT not in user_permissions:
            raise Unauthorized

        institution_id = current_user["institution"]["institutionId"]

        usecase = GetInstitutionAIConfigUsecase(
            config_repository=InstitutionAIConfigRepository(db)
        )

        request_dto = GetInstitutionAIConfigRequestDTO(
            institution_id=institution_id,
        )

        response_dto = await usecase.execute(request_dto)
        return TutorAvailabilityResponse(available=response_dto.configured)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.post("/", response_model=ChatbotConversationResponse)
async def ask_for_hint(
        targetExerciseId: int,
        conversation: ChatbotConversationRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.REQUEST_HINT not in user_permissions:
            raise Unauthorized

        institution_id = current_user["institution"]["institutionId"]

        model_resolver = ModelResolver(
            config_repository=InstitutionAIConfigRepository(db),
            cipher=ConfigCipher.from_env()
        )
        model = await model_resolver.resolve(institution_id)
        tutor = PydanticAITutor(model)

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = ask_for_hint_usecase.AskForHintUsecase(
            tutor=tutor,
            chatbot_conversation_repository=ChatbotConversationRepository(db),
            exercise_repository=ExerciseRepository(db),
        )

        request_dto = ask_for_hint_request_dto.AskForHintRequestDTO(
            exercise_id=targetExerciseId,
            student_id=current_user["accountId"],
            student_query=conversation.student_query,
            student_code=conversation.student_code,
        )

        response_dto = await usecase.execute(request_dto)
        return ChatbotConversationResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except AINotConfigured:
        raise HTTPException(status_code=503, detail=_AI_NOT_CONFIGURED_DETAIL)
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{chatbot_conversation_id}", response_model=ChatbotConversationResponse)
async def update_chatbot_conversation(
        targetExerciseId: int,
        conversation: ChatbotConversationRequest,
        chatbot_conversation_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.REQUEST_HINT not in user_permissions:
            raise Unauthorized

        institution_id = current_user["institution"]["institutionId"]

        model_resolver = ModelResolver(
            config_repository=InstitutionAIConfigRepository(db),
            cipher=ConfigCipher.from_env()
        )

        model = await model_resolver.resolve(institution_id)
        tutor = PydanticAITutor(model)

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = update_chatbot_conversation_usecase.\
            UpdateChatbotConversationUsecase(
                tutor=tutor,
                chatbot_conversation_repository=ChatbotConversationRepository(db),
                exercise_repository=ExerciseRepository(db),
            )

        request_dto = update_chatbot_conversation_request_dto.\
            UpdateChatbotConversationRequestDTO(
                exercise_id=targetExerciseId,
                chatbot_conversation_id=chatbot_conversation_id,
                student_id=current_user["accountId"],
                student_query=conversation.student_query,
                student_code=conversation.student_code,
            )

        response_dto = await usecase.execute(request_dto)
        return ChatbotConversationResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except AINotConfigured:
        raise HTTPException(status_code=503, detail=_AI_NOT_CONFIGURED_DETAIL)
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("", response_model=ChatbotConversationDeletedResponse)
async def delete_chatbot_conversation(
        targetExerciseId: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.REQUEST_HINT not in user_permissions:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = delete_chatbot_conversation_usecase.\
            DeleteChatbotConversationUsecase(ChatbotConversationRepository(db))

        request_dto = delete_chatbot_conversation_request_dto.\
            DeleteChatbotConversationRequestDTO(
                exercise_id=targetExerciseId,
                student_id=current_user['accountId'],
            )

        response_dto = await usecase.execute(request_dto)
        return ChatbotConversationDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
