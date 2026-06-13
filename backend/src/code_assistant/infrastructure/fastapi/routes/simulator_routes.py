from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos import (
    find_one_simulator_request_dto, create_simulator_request_dto,
    update_simulator_request_dto, delete_simulator_request_dto,
    find_all_simulator_request_dto, generate_simulator_code_request_dto
)
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    get_institution_ai_config_request_dto import \
        GetInstitutionAIConfigRequestDTO

# Usecases
from src.code_assistant.application.usecases.simulator_usecases import (
    find_one_simulator_usecase, find_all_simulator_usecase,
    create_simulator_usecase, update_simulator_usecase,
    delete_simulator_usecase, generate_simulator_code_usecase
)
from src.code_assistant.application.usecases.institution_usecases.\
    get_institution_ai_config_usecase import GetInstitutionAIConfigUsecase

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.simulator_repository import \
        SimulatorRepository
from src.code_assistant.infrastructure.repositories.sqlalchemy_postgresql_repository.\
    institution_ai_config_repository import InstitutionAIConfigRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.simulator import (
    SimulatorResponse, SimulatorDeletedResponse,
    GenerateSimulatorCodeResponse, SimulatorAIAvailabilityResponse,
)

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    SimulatorRequest, GenerateSimulatorCodeRequest,
)

# AI
from src.code_assistant.infrastructure.ai.model_resolver import ModelResolver
from src.code_assistant.infrastructure.ai.pydantic_ai_simulator_author import (
    PydanticAISimulatorAuthor,
)
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher
from src.code_assistant.application.interfaces.simulator_author_interface import (
    SimulatorAuthorMessage,
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized, AINotConfigured,
)


router = APIRouter()


_AI_NOT_CONFIGURED_DETAIL = (
    "The AI tutor has not been set up for your institution yet."
)

_READ_SIMULATOR_PERMISSIONS = {
    Permission.AUTHOR_SIMULATOR,
    Permission.AUTHOR_COURSE,
    Permission.TAKE_COURSE,
    Permission.GRADE_SUBMISSIONS,
}

_LIST_SIMULATORS_PERMISSIONS = {
    Permission.AUTHOR_COURSE,
    Permission.AUTHOR_SIMULATOR
}

_MODIFY_SIMULATOR_PERMISSIONS = {
    Permission.AUTHOR_SIMULATOR
}


@router.get("/ai_availability", response_model=SimulatorAIAvailabilityResponse)
async def get_simulator_ai_availability(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        usecase = GetInstitutionAIConfigUsecase(
            config_repository=InstitutionAIConfigRepository(db)
        )

        request_dto = GetInstitutionAIConfigRequestDTO(
            institution_id=int(current_user["institution"]["institutionId"]),
        )

        response_dto = await usecase.execute(request_dto)
        return SimulatorAIAvailabilityResponse(available=response_dto.configured)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.post("/generate_code", response_model=GenerateSimulatorCodeResponse)
async def generate_simulator_code(
        body: GenerateSimulatorCodeRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        institution_id = int(current_user["institution"]["institutionId"])

        model_resolver = ModelResolver(
            config_repository=InstitutionAIConfigRepository(db),
            cipher=ConfigCipher.from_env(),
        )
        model = await model_resolver.resolve(institution_id)
        author = PydanticAISimulatorAuthor(model)

        usecase = generate_simulator_code_usecase.GenerateSimulatorCodeUsecase(
            author=author,
        )

        request_dto = generate_simulator_code_request_dto.\
            GenerateSimulatorCodeRequestDTO(
                current_code=body.current_code,
                instructor_message=body.instructor_message,
                history=[
                    SimulatorAuthorMessage(
                        role=turn.role,  # type: ignore[arg-type]
                        content=turn.content,
                    )
                    for turn in body.history
                ],
            )

        response_dto = await usecase.execute(request_dto)
        return GenerateSimulatorCodeResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except AINotConfigured:
        raise HTTPException(status_code=503, detail=_AI_NOT_CONFIGURED_DETAIL)
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{simulator_id}", response_model=SimulatorResponse)
async def find_one_simulator(
        simulator_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _READ_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        usecase = find_one_simulator_usecase.FindOneSimulatorUsecase(
            SimulatorRepository(db)
        )

        request_dto = find_one_simulator_request_dto.\
            FindOneSimulatorRequestDTO(
                simulator_id=simulator_id,
                institution_id=current_user['institution']['institutionId'],
            )

        response_dto = await usecase.execute(request_dto)
        return SimulatorResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=list[SimulatorResponse])
async def find_all_simulators(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _LIST_SIMULATORS_PERMISSIONS):
            raise Unauthorized

        usecase = find_all_simulator_usecase.FindAllSimulatorUsecase(
            SimulatorRepository(db)
        )

        request_dto = find_all_simulator_request_dto.FindAllSimulatorRequestDTO(
            institution_id=int(current_user['institution']['institutionId'])
        )

        response_dto = await usecase.execute(request_dto)
        return [
            SimulatorResponse.model_validate(simulator)
            for simulator in response_dto.all_simulators
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=SimulatorResponse)
async def create_simulator(
        simulator: SimulatorRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        usecase = create_simulator_usecase.CreateSimulatorUsecase(
            SimulatorRepository(db)
        )


        request_dto = create_simulator_request_dto.CreateSimulatorRequestDTO(
            name=simulator.name,
            app_code=simulator.app_code,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return SimulatorResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{simulator_id}", response_model=SimulatorResponse)
async def update_simulator(
        simulator_id: int,
        simulator: SimulatorRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        usecase = update_simulator_usecase.UpdateSimulatorUsecase(
            SimulatorRepository(db)
        )

        request_dto = update_simulator_request_dto.UpdateSimulatorRequestDTO(
            simulator_id=simulator_id,
            name=simulator.name,
            app_code=simulator.app_code,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return SimulatorResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{simulator_id}", response_model=SimulatorDeletedResponse)
async def delete_simulator(
        simulator_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_SIMULATOR_PERMISSIONS):
            raise Unauthorized

        repository = SimulatorRepository(db)

        await find_one_simulator_usecase.FindOneSimulatorUsecase(
            repository
        ).execute(
            find_one_simulator_request_dto.FindOneSimulatorRequestDTO(
                simulator_id=simulator_id,
                institution_id=int(current_user['institution']['institutionId']),
            )
        )

        usecase = delete_simulator_usecase.DeleteSimulatorUsecase(repository)

        request_dto = delete_simulator_request_dto.DeleteSimulatorRequestDTO(
            simulator_id=simulator_id
        )

        response_dto = await usecase.execute(request_dto)
        return SimulatorDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete a simulator while it is used by at least one exercise!",
        )
