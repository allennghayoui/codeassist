import smtplib
from email.mime.text import MIMEText

# Interfaces
from src.code_assistant.application.interfaces.email_service_interface import IEmailService


class GmailEmailService(IEmailService):
    
    def __init__(self, gmail_user: str, gmail_password: str):
        self._gmail_user = gmail_user
        self._gmail_password = gmail_password
        self._smtp_server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    
    
    def send_email(self, sender: str, recipient: str, body: str, subject: str):
        message = MIMEText(body)
        
        message["Subject"] = subject
        message["From"] = sender
        message["To"] = recipient
        
        with self._smtp_server as server:
            server.login(self._gmail_user, self._gmail_password)
            
            server.sendmail(
                from_addr=sender,
                to_addrs=recipient,
                msg=message.as_string()
            )