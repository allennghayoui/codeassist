# Entities
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage

# Interfaces
from src.code_assistant.application.interfaces.tutor_interface import \
    ITutor, HintRequest
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    chatbot_conversation_repository_interface import IChatbotConversationRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.ask_for_hint_request_dto \
        import AskForHintRequestDTO
from src.code_assistant.application.dtos.responses.\
    chatbot_conversation_response_dtos.ask_for_hint_response_dto \
        import AskForHintResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class AskForHintUsecase(IUsecase[AskForHintRequestDTO, AskForHintResponseDTO]):

    def __init__(self, tutor: ITutor,
            chatbot_conversation_repository: IChatbotConversationRepository,
            exercise_repository: IExerciseRepository,
        ):
        self._tutor = tutor
        self._chatbot_conversation_repository = chatbot_conversation_repository
        self._exercise_repository = exercise_repository


    async def execute(self, usecase_request: AskForHintRequestDTO) -> AskForHintResponseDTO:
        exercise = await self._exercise_repository.find_one_exercise(
            usecase_request.exercise_id
        )

        if exercise is None:
            raise NoRecordFound("Exercise not found")

        hint_request = HintRequest(
            exercise_given=exercise.exercise_given or "",
            programming_concepts=[
                concept.name for concept in (exercise.programming_concepts or frozenset())
            ],
            student_code=usecase_request.student_code,
            student_query=usecase_request.student_query,
        )

        hint = await self._tutor.give_hint(hint_request)

        student_message = ChatbotConversationMessage(
            role="user", content=usecase_request.student_query
        )
        tutor_message = ChatbotConversationMessage(
            role="assistant", content=hint.message
        )

        chatbot_conversation = await self._chatbot_conversation_repository.\
            create_chatbot_conversation(
                student_id=usecase_request.student_id,
                exercise_id=usecase_request.exercise_id,
                conversation_messages=[student_message, tutor_message],
            )

        return AskForHintResponseDTO(
            chatbot_conversation_id=chatbot_conversation.chatbot_conversation_id,
            chatbot_conversation_messages=chatbot_conversation.chatbot_conversation_messages,
        )
