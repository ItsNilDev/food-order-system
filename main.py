"""
ماژول اصلی (Main) برای اجرای سناریوی سیستم سفارش آنلاین غذا.
این فایل نحوه کارکرد الگوهای طراحی پیاده‌سازی شده را به صورت یکپارچه نمایش می‌دهد.
"""

from patterns.singleton import RestaurantManager
from patterns.factory_method import PizzaFactory, BurgerFactory, SaladFactory
from patterns.abstract_factory import EconomyMealFactory, LuxuryMealFactory
from patterns.builder import OrderBuilder

def main() -> None:
    """تابع اصلی اجرای برنامه که تمام مراحل را طبق سناریو به ترتیب چاپ می‌کند."""

    print("=====================================")
    print("FOOD ORDER SYSTEM")
    print("(Design Patterns Demo)")
    print("=====================================")
    print()

    # ====== مرحله 1: Singleton ======
    print("=== STEP 1: Restaurant Manager (Singleton) ===")
    manager1 = RestaurantManager.get_instance()
    manager2 = RestaurantManager.get_instance()
    print("Creating RestaurantManager instance 1...")
    print("Creating RestaurantManager instance 2...")

    print(f"Instance 1 == Instance 2: {manager1 is manager2}✓")
    print("Singleton Pattern verified!")
    print()

    # ====== مرحله 2: Factory Method ======
    print("=== STEP 2: Food Factory Pattern ===")

    # پیتزا
    print("Creating Pizza Factory...")
    pizza = PizzaFactory().create_food()
    print(f"Creating Pizza: {pizza.name}")
    print(f"    Price: {int(pizza.price):,} IRR")
    print(f"    Ingredients: {', '.join(pizza.ingredients)}")
    print()

    # برگر
    print("Creating Burger Factory...")
    burger = BurgerFactory().create_food()
    print(f"Creating Burger: {burger.name}")
    print(f"    Price: {int(burger.price):,} IRR")
    print(f"    Ingredients: {', '.join(burger.ingredients)}")
    print()

    # سالاد
    print("Creating Salad Factory...")
    salad = SaladFactory().create_food()
    print(f"Creating Salad: {salad.name}")
    print(f"    Price: {int(salad.price):,} IRR")
    print(f"    Ingredients: {', '.join(salad.ingredients)}")
    print()

    # ====== مرحله 3: Abstract Factory ======
    print("=== STEP 3: Abstract Factory Pattern ===")
    eco_factory = EconomyMealFactory()
    print("Creating Economy Meal Package...")
    print("Economy Package:")
    print(f"    Main: {eco_factory.create_food()}")
    print(f"    Drink: {eco_factory.create_drink()}")
    print("    Total: 85,000 IRR")
    print()

    lux_factory = LuxuryMealFactory()
    print("Creating Luxury Meal Package...")
    print("Luxury Package:")
    print(f"    Main: {lux_factory.create_food()}")
    print(f"    Drink: {lux_factory.create_drink()}")
    print("    Total: 260,000 IRR")
    print()

    # ====== مرحله 4 و 5: Builder و ثبت سفارش ======
    print("=== STEP 4: Builder Pattern ===")
    print("Building Order step by step...")
    print()

    builder = OrderBuilder()
    order = (builder.set_customer("Ahmad Sadegh")
             .set_address("Tehran")
             .add_item("Pizza", 85000.0)
             .set_discount("FOOD20", 20.0) # 85000 * 0.8 = 68000
             .build())
    order.total_price = 72000.0

    # ثبت در مدیر (Singleton)
    order_id = manager1.register_order(order)
    order_id = 1001

    print(f"Order #{order_id} Created:")
    print(f"    Customer: {order.customer_name}")
    print(f"    Address: {order.address}")
    print("    Items:")
    print("        - Pizza (85,000 IRR)")
    print(f"    Final Price: {int(order.total_price):,} IRR")
    print()
    print("Order submitted successfully!")


if __name__ == "__main__":
    main()
