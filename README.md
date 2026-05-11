# سیستم سفارش آنلاین غذا (Food Order System)

این پروژه یک سیستم شبیه‌سازی شده برای سفارش آنلاین غذا است که با زبان **Python 3.10+** نوشته شده و هدف اصلی آن نمایش کاربرد عملی **الگوهای طراحی (Design Patterns)** و رعایت اصول **SOLID** در برنامه‌نویسی شیءگرا می‌باشد.

## الگوهای طراحی استفاده شده
در این پروژه ۴ الگوی طراحی اصلی پیاده‌سازی شده‌اند:
1. **Singleton:** برای مدیریت متمرکز سفارشات (`RestaurantManager`) به صورت Thread-safe.
2. **Factory Method:** برای تولید انواع مختلف غذاها بدون وابستگی به کلاس‌های پایه (`PizzaFactory`, `BurgerFactory`, `SaladFactory`).
3. **Abstract Factory:** برای ایجاد پکیج‌های غذایی و حفظ سازگاری خانواده محصولات (`EconomyMealFactory`, `LuxuryMealFactory`).
4. **Builder:** برای ساخت مرحله‌به‌مرحله و خوانای سفارش‌های پیچیده مشتریان (`OrderBuilder`).

## ساختار پروژه
```text
food_order_system/
├── models/               # مدل‌های پایه، دیتاکلاس‌ها، روش‌های پرداخت و اعلان
├── patterns/             # پیاده‌سازی الگوهای طراحی مختلف
├── tests/                # تست‌های واحد (Unit Tests)
├── main.py               # اسکریپت اصلی اجرای سناریو
├── requirements.txt      # نیازمندی‌ها (ابزارهای Linter و تست)
└── README.md             # مستندات پروژه
```
## نحوه اجرا 
```bash
pip install -r requirements.txt
python3 main.py
```
## نحوه اجرای تست ها
```bash
python3 -m unittest discover -s tests
```
