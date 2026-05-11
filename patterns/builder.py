from models.order import Order

class OrderBuilder:
    """الگوی Builder برای ساخت مرحله‌به‌مرحله سفارش پیچیده."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> "OrderBuilder":
        """ریست کردن وضعیت سازنده برای شروع یک سفارش جدید."""
        self._order = Order()
        return self

    def set_customer(self, name: str) -> "OrderBuilder":
        self._order.customer_name = name
        return self

    def set_address(self, address: str) -> "OrderBuilder":
        self._order.address = address
        return self

    def add_item(self, item_name: str, price: float) -> "OrderBuilder":
        self._order.items.append(item_name)
        self._order.total_price += price
        return self

    def set_payment_method(self, method: str) -> "OrderBuilder":
        self._order.payment_method = method
        return self

    def set_discount(self, code: str, percent: float) -> "OrderBuilder":
        self._order.discount_code = code
        self._order.total_price *= (1 - percent / 100)
        return self

    def set_meta(self, note: str, notify: str) -> "OrderBuilder":
        self._order.special_note = note
        self._order.notification_type = notify
        return self

    def build(self) -> Order:
        """تکمیل و بازگرداندن شیء سفارش ساخته شده."""
        result = self._order
        self.reset()
        return result

class OrderDirector:
    """کلاس کارگردان برای ساخت سفارش‌های از پیش تعیین شده و استاندارد."""

    def __init__(self, builder: OrderBuilder) -> None:
        self._builder = builder

    def construct_standard_pizza_order(self, customer: str, address: str) -> Order:
        """ساخت یک سفارش استاندارد پیتزا."""
        return (self._builder
                .reset()
                .set_customer(customer)
                .set_address(address)
                .add_item("Pizza Margherita", 85000.0)
                .set_payment_method("Online")
                .build())
