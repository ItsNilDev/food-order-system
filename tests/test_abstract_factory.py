import unittest
from patterns.abstract_factory import EconomyMealFactory, LuxuryMealFactory, StandardMealFactory

class TestAbstractFactory(unittest.TestCase):
    """تست‌های مربوط به الگوی Abstract Factory."""

    def test_economy_package(self) -> None:
        """تست سازگاری اقلام در پکیج اقتصادی."""
        factory = EconomyMealFactory()
        self.assertIn("Pizza Simple", factory.create_food())
        self.assertIn("Water", factory.create_drink())

    def test_standard_package(self) -> None:
        """تست اقلام پکیج معمولی."""
        factory = StandardMealFactory()
        self.assertIn("Burger", factory.create_food())
        self.assertIn("Soda", factory.create_drink())

    def test_luxury_package(self) -> None:
        """تست اقلام پکیج لوکس."""
        factory = LuxuryMealFactory()
        self.assertIn("Steak", factory.create_food())
        self.assertIn("Wine", factory.create_drink())
        self.assertIn("Tiramisu", factory.create_dessert())
