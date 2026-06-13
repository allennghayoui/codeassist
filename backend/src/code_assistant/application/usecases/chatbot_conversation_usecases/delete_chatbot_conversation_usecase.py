# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    chatbot_conversation_repository_interface import \
        IChatbotConversationRepository

# DTOs
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.delete_chatbot_conversation_request_dto \
        import DeleteChatbotConversationRequestDTO
from src.code_assistant.application.dtos.responses.\
    chatbot_conversation_response_dtos.delete_chatbot_conversation_response_dto \
        import DeleteChatbotConversationResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteChatbotConversationUsecase(
        IUsecase[
            DeleteChatbotConversationRequestDTO,
            DeleteChatbotConversationResponseDTO,
        ]
    ):

    def __init__(self,
            chatbot_conversation_repository: IChatbotConversationRepository,
        ):
        self._repository = chatbot_conversation_repository


    async def execute(
            self, usecase_request: DeleteChatbotConversationRequestDTO
        ) -> DeleteChatbotConversationResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "ChatbotConversation ID required to delete is missing"
            )

        deleted_chatbot_conversation = \
            await self._repository.delete_chatbot_conversation(
                student_id=usecase_request.student_id,
                exercise_id=usecase_request.exercise_id
            )

        if deleted_chatbot_conversation is None:
            raise NoRecordFound("Chatbot conversation not found")

        # The repo returns the deleted chatbot_conversation_id (or None). Use
        # the request DTO's (student_id, exercise_id) to echo back what was
        # deleted — same shape the caller asked for.
        return DeleteChatbotConversationResponseDTO(
            student_id=usecase_request.student_id,
            exercise_id=usecase_request.exercise_id,
        )
