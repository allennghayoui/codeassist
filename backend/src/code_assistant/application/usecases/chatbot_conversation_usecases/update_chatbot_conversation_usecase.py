# Entities
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage

# Interfaces
from src.code_assistant.application.interfaces.tutor_interface import \
    ITutor, HintRequest, TutorMessage
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    chatbot_conversation_repository_interface import \
        IChatbotConversationRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.update_chatbot_conversation_request_dto \
        import UpdateChatbotConversationRequestDTO
from src.code_assistant.application.dtos.responses.\
    chatbot_conversation_response_dtos.update_chatbot_conversation_response_dto \
        import UpdateChatbotConversationResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateChatbotConversationUsecase(
        IUsecase[
            UpdateChatbotConversationRequestDTO,
            UpdateChatbotConversationResponseDTO,
        ]
    ):

    def __init__(self, tutor: ITutor,
            chatbot_conversation_repository: IChatbotConversationRepository,
            exercise_repository: IExerciseRepository,
        ):
        self._tutor = tutor
        self._chatbot_conversation_repository = chatbot_conversation_repository
        self._exercise_repository = exercise_repository


    async def execute(
            self, usecase_request: UpdateChatbotConversationRequestDTO
        ) -> UpdateChatbotConversationResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update a chatbot_conversation is missing"
            )

        exercise = await self._exercise_repository.find_one_exercise(
            usecase_request.exercise_id
        )

        if exercise is None:
            raise NoRecordFound("Exercise not found")

        conversation = await self._chatbot_conversation_repository.\
            find_one_chatbot_conversation(
                exercise_id=usecase_request.exercise_id,
                student_id=usecase_request.student_id,
            )

        if conversation is None:
            raise NoRecordFound("Chatbot conversation not found")

        history = [
            TutorMessage(
                role="assistant" if message.role == "assistant" else "user",
                content=message.content,
            )
            for message in conversation.chatbot_conversation_messages
        ]

        hint_request = HintRequest(
            exercise_given=exercise.exercise_given or "",
            programming_concepts=[
                concept.name
                for concept in (exercise.programming_concepts or frozenset())
            ],
            student_code=usecase_request.student_code,
            student_query=usecase_request.student_query,
            history=history,
        )

        hint = await self._tutor.give_hint(hint_request)

        student_message = ChatbotConversationMessage(
            role="user", content=usecase_request.student_query
        )
        tutor_message = ChatbotConversationMessage(
            role="assistant", content=hint.message
        )

        chatbot_conversation = await self._chatbot_conversation_repository.\
            update_chatbot_conversation(
                chatbot_conversation_id=conversation.chatbot_conversation_id,
                conversation_messages=[student_message, tutor_message],
            )

        if chatbot_conversation is None:
            raise NoRecordFound("Chatbot conversation not found")

        return UpdateChatbotConversationResponseDTO(
            chatbot_conversation_id=chatbot_conversation.chatbot_conversation_id,
            chatbot_conversation_messages=chatbot_conversation.chatbot_conversation_messages
        )
