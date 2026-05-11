from abc import ABC, abstractmethod

class MealPackageFactory(ABC):
    """الگوی Abstract Factory برای تولید خانواده‌ای از محصولات (غذا، نوشیدنی، دسر)."""

    @abstractmethod
    def create_food(self) -> str:
        pass

    @abstractmethod
    def create_drink(self) -> str:
        pass

    @abstractmethod
    def create_dessert(self) -> str:
        pass

class EconomyMealFactory(MealPackageFactory):
    """کارخانه پکیج اقتصادی."""
    def create_food(self) -> str:
        return "Pizza Simple - 70,000 IRR"

    def create_drink(self) -> str:
        return "Water - 5,000 IRR"

    def create_dessert(self) -> str:
        return "Jello - 10,000 IRR"

class StandardMealFactory(MealPackageFactory):
    """کارخانه پکیج معمولی."""
    def create_food(self) -> str:
        return "Burger Menu - 100,000 IRR"

    def create_drink(self) -> str:
        return "Soda - 15,000 IRR"

    def create_dessert(self) -> str:
        return "Ice Cream - 20,000 IRR"

class LuxuryMealFactory(MealPackageFactory):
    """کارخانه پکیج لوکس."""
    def create_food(self) -> str:
        return "Steak Premium - 150,000 IRR"

    def create_drink(self) -> str:
        return "Wine - 80,000 IRR"

    def create_dessert(self) -> str:
        return "Tiramisu - 30,000 IRR"
