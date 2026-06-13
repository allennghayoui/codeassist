# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    chatbot_conversation_repository_interface import \
        IChatbotConversationRepository

# DTOs
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.find_one_chatbot_conversation_request_dto \
        import FindOneChatbotConversationRequestDTO
from src.code_assistant.application.dtos.responses.\
    chatbot_conversation_response_dtos.find_one_chatbot_conversation_response_dto \
        import FindOneChatbotConversationResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class FindOneChatbotConversationUsecase(
        IUsecase[
            FindOneChatbotConversationRequestDTO,
            FindOneChatbotConversationResponseDTO,
        ]
    ):

    def __init__(self,
            chatbot_conversation_repository: IChatbotConversationRepository,
        ):
        self._repository = chatbot_conversation_repository


    async def execute(
            self, usecase_request: FindOneChatbotConversationRequestDTO
        ) -> FindOneChatbotConversationResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Missing key identifier for the chatbot conversation record."
            )

        chatbot_conversation = await self._repository.find_one_chatbot_conversation(
            exercise_id=usecase_request.exercise_id,
            student_id=usecase_request.student_id
        )

        return FindOneChatbotConversationResponseDTO(
            chatbot_conversation_id=
                chatbot_conversation.chatbot_conversation_id
                if chatbot_conversation is not None else None,
            chatbot_conversation_messages=
                chatbot_conversation.chatbot_conversation_messages
                if chatbot_conversation is not None else []
        )
