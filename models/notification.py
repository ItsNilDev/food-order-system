from abc import ABC, abstractmethod

class Notification(ABC):
    """کلاس انتزاعی برای سیستم ارسال اعلان به مشتری."""

    @abstractmethod
    def send_message(self, message: str) -> str:
        """متد ارسال پیام."""
        pass

class SMSNotification(Notification):
    """ارسال اعلان از طریق پیامک."""

    def send_message(self, message: str) -> str:
        return f"SMS Sent: {message}"

class EmailNotification(Notification):
    """ارسال اعلان از طریق ایمیل."""

    def send_message(self, message: str) -> str:
        return f"Email Sent: {message}"
