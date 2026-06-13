# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    difficulty_level_repository_interface import IDifficultyLevelRepository

# DTOs
from src.code_assistant.application.dtos.requests.empty_request import EmptyRequest
from src.code_assistant.application.dtos.responses.difficulty_level_response_dtos.\
    find_all_difficulty_level_response_dto import FindAllDifficultyLevelResponseDTO


class FindAllDifficultyLevelUsecase(
        IUsecase[EmptyRequest, FindAllDifficultyLevelResponseDTO]
    ):

    def __init__(self,
            difficulty_level_repository: IDifficultyLevelRepository,
        ):
        self._repository = difficulty_level_repository


    async def execute(
            self, usecase_request: EmptyRequest
        ) -> FindAllDifficultyLevelResponseDTO:

        all_difficulty_levels = await self._repository.find_all_difficulty_level()

        return FindAllDifficultyLevelResponseDTO(all_difficulty_levels)
