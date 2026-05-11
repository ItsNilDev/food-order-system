from dataclasses import dataclass, field
from typing import List

@dataclass
class Order:
    """کلاس نگه‌دارنده اطلاعات یک سفارش."""
    customer_name: str = ""
    address: str = ""
    items: List[str] = field(default_factory=list)
    payment_method: str = ""
    discount_code: str = ""
    total_price: float = 0.0
    status: str = "PENDING"
    special_note: str = ""
    notification_type: str = "SMS"

    def __str__(self) -> str:
        """نمایش وضعیت کلی سفارش."""
        return f"Order for {self.customer_name} at {self.address} - Total: {self.total_price:,} IRR"
