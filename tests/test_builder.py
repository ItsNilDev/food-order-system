import unittest
from patterns.builder import OrderBuilder, OrderDirector
from models.order import Order

class TestBuilderPattern(unittest.TestCase):
    """تست‌های مربوط به الگوی Builder و Director."""

    def test_custom_order_building(self) -> None:
        """تست ساخت مرحله‌ای یک سفارش سفارشی همراه با تخفیف."""
        builder = OrderBuilder()
        order = (builder.set_customer("Ali")
                 .add_item("Burger", 50000.0)
                 .set_discount("OFF10", 10.0)
                 .build())

        self.assertEqual(order.customer_name, "Ali")
        self.assertEqual(order.total_price, 45000.0) # 10% تخفیف اعمال شده است
        self.assertIsInstance(order, Order)

    def test_order_director(self) -> None:
        """تست کلاس کارگردان در ساخت سفارش استاندارد."""
        builder = OrderBuilder()
        director = OrderDirector(builder)
        order = director.construct_standard_pizza_order("Sara", "Tehran")

        self.assertEqual(order.customer_name, "Sara")
        self.assertEqual(order.address, "Tehran")
        self.assertEqual(order.payment_method, "Online")
        self.assertEqual(len(order.items), 1)
