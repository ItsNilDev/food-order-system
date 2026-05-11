from threading import Lock
from typing import Any

class RestaurantManager:
    """
    الگوی Singleton برای مدیریت متمرکز سیستم.
    این کلاس Thread-safe است تا در محیط‌های چندنخی به درستی کار کند.
    """
    _instance = None
    _lock = Lock()

    def __new__(cls) -> Any:
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance.orders =[]
        return cls._instance

    @classmethod
    def get_instance(cls) -> "RestaurantManager":
        """دسترسی به نمونه‌ی یکتای کلاس."""
        return cls()

    def register_order(self, order: Any) -> int:
        """ثبت سفارش جدید و بازگرداندن شناسه سفارش."""
        self.orders.append(order)
        return 1000 + len(self.orders)
