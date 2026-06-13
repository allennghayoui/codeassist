

class ChatbotConversationMessage:
    
    def __init__(self, role: str, content: str):
        self._role = role
        self._content = content
    
    
    @property
    def role(self) -> str:
        return self._role
    @role.setter
    def role(self, new_role: str):
        self._role = new_role
    
    
    @property
    def content(self) -> str:
        return self._content
    @content.setter
    def content(self, new_content: str):
        self._content = new_content
