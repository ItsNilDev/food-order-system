import unittest
from patterns.factory_method import PizzaFactory, BurgerFactory, SaladFactory
from models.food import Pizza, Burger, Salad

class TestFactoryMethod(unittest.TestCase):
    """تست‌های مربوط به الگوی Factory Method."""

    def test_pizza_factory(self) -> None:
        """بررسی ساخت صحیح پیتزا."""
        factory = PizzaFactory()
        food = factory.create_food()
        self.assertIsInstance(food, Pizza)
        self.assertEqual(food.price, 85000.0)

    def test_burger_factory(self) -> None:
        """بررسی ساخت صحیح برگر."""
        factory = BurgerFactory()
        food = factory.create_food()
        self.assertIsInstance(food, Burger)
        self.assertIn("beef patty", food.ingredients)

    def test_salad_factory(self) -> None:
        """بررسی ساخت صحیح سالاد."""
        factory = SaladFactory()
        food = factory.create_food()
        self.assertIsInstance(food, Salad)
        self.assertEqual(food.name, "Salad Caesar")
