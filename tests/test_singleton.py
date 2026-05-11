import unittest
import threading
from patterns.singleton import RestaurantManager

class TestSingleton(unittest.TestCase):
    """تست‌های مربوط به الگوی Singleton."""

    def test_singleton_instance_equality(self) -> None:
        """بررسی اینکه فقط یک نمونه در حافظه ساخته می‌شود."""
        manager1 = RestaurantManager.get_instance()
        manager2 = RestaurantManager.get_instance()
        self.assertIs(manager1, manager2)

    def test_singleton_thread_safety(self) -> None:
        """بررسی Thread-safe بودن Singleton."""
        instances =[]

        def create_instance() -> None:
            instances.append(RestaurantManager.get_instance())

        threads =[threading.Thread(target=create_instance) for _ in range(5)]
        for t in threads: t.start()
        for t in threads: t.join()

        # تمام نمونه‌های ایجاد شده در تردها باید یکسان باشند
        for instance in instances:
            self.assertIs(instance, instances[0])

    def test_order_registration(self) -> None:
        """بررسی عملکرد متد ثبت سفارش و مدیریت یکپارچه داده."""
        manager = RestaurantManager.get_instance()
        initial_count = len(manager.orders)
        manager.register_order("Test Order")
        self.assertEqual(len(manager.orders), initial_count + 1)
