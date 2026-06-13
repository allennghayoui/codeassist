from abc import ABC, abstractmethod


class IEmailService(ABC):
    
    @abstractmethod
    def send_email(self, sender: str,  recipient: str, body: str, subject: str):
        ...