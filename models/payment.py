from abc import ABC, abstractmethod

class Payment(ABC):
    """کلاس انتزاعی برای استراتژی‌ها/روش‌های پرداخت."""

    @abstractmethod
    def process_payment(self, amount: float) -> str:
        """پردازش مبلغ تعیین شده."""
        pass

class OnlinePayment(Payment):
    """کلاس پرداخت آنلاین."""

    def process_payment(self, amount: float) -> str:
        return f"Payment of {amount:,} IRR processed via Online Gateway."

class CashPayment(Payment):
    """کلاس پرداخت نقدی (در محل)."""

    def process_payment(self, amount: float) -> str:
        return f"Payment of {amount:,} IRR will be collected in cash upon delivery."
