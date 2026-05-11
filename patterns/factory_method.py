from abc import ABC, abstractmethod
from models.food import Food, Pizza, Burger, Salad

class FoodFactory(ABC):
    """کارخانه انتزاعی برای ساخت انواع غذا."""

    @abstractmethod
    def create_food(self) -> Food:
        """متد کارخانه‌ای برای تولید غذا."""
        pass

class PizzaFactory(FoodFactory):
    """کارخانه ساخت پیتزا."""
    def create_food(self) -> Food:
        return Pizza("Pizza", 85000.0,["dough", "sauce", "panir pizza"])

class BurgerFactory(FoodFactory):
    """کارخانه ساخت برگر."""
    def create_food(self) -> Food:
        return Burger("Burger", 65000.0,["bun", "meat", "lettuce", "tomato"])

class SaladFactory(FoodFactory):
    """کارخانه ساخت سالاد."""
    def create_food(self) -> Food:
        return Salad("Salad Caesar", 45000.0, ["romaine", "croutons", "parmesan", "dressing"])
