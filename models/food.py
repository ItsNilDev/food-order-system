from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

@dataclass
class Food(ABC):
    """کلاس انتزاعی پایه برای تمامی غذاها."""
    name: str
    price: float
    ingredients: List[str]

    @abstractmethod
    def __str__(self) -> str:
        """برگرداندن اطلاعات غذا به صورت رشته."""
        pass

class Pizza(Food):
    """محصول مشخص: پیتزا."""
    def __str__(self) -> str:
        return f"Pizza: {self.name} ({self.price:,} IRR)"

class Burger(Food):
    """محصول مشخص: برگر."""
    def __str__(self) -> str:
        return f"Burger: {self.name} ({self.price:,} IRR)"

class Salad(Food):
    """محصول مشخص: سالاد."""
    def __str__(self) -> str:
        return f"Salad: {self.name} ({self.price:,} IRR)"
