from uuid import uuid4

from tests.shared.mock_chatbot_conversation_message import \
    MockChatbotConversationMessage


class MockChatbotConversation:
    def __init__(self):
        
        self._chatbot_conversation_id=uuid4().int
        self._chatbot_conversation_messages= \
            [MockChatbotConversationMessage]