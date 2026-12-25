# class Order:
#     def __init__(self, c_type, total, items):
#         self.c_type = c_type  # відкрите поле: "regular", "vip", "employee"
#         self.total = total    # відкрите поле: сума замовлення (1..100000)
#         self.items = items    # відкрите поле: кількість товарів (1..100)

#     def calc(self):
#         # Перевірка коректності даних
#         if self.total < 1 or self.total > 100000:
#             raise ValueError("Некоректна сума замовлення")
#         if self.items < 1 or self.items > 100:
#             raise ValueError("Некоректна кількість товарів")

#         # Розрахунок знижки залежно від типу клієнта
#         d = 0
#         if self.c_type == "regular":
#             if self.total >= 5000:
#                 d = self.total * 0.05
#         elif self.c_type == "vip":
#             d = self.total * 0.15
#         elif self.c_type == "employee":
#             d = self.total * 0.25

#         res = self.total - d
#         # Доставка
#         if res < 1000:
#             res = res + 100
#         return round(res, 2)

from abc import ABC, abstractmethod 

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate_discount(self, total: float) -> float:
        pass


class RegularDiscount(DiscountStrategy):
    def calculate_discount(self, total: float) -> float:
        return total * 0.05 if total >= 5000 else 0.0


class VipDiscount(DiscountStrategy):
    def calculate_discount(self, total: float) -> float:
        return total * 0.15


class EmployeeDiscount(DiscountStrategy):
    def calculate_discount(self, total: float) -> float:
        return total * 0.25


class Order:
    MIN_TOTAL = 1
    MAX_TOTAL = 100000
    MIN_ITEMS = 1
    MAX_ITEMS = 100
    FREE_SHIPPING_THRESHOLD = 1000
    SHIPPING_COST = 100

    def __init__(self, discount_strategy: DiscountStrategy, total: float, items: int):
        self._discount_strategy = discount_strategy
        self._total = total
        self._items = items

    @property
    def total(self) -> float:
        return self._total

    @property
    def items(self) -> int:
        return self._items

    def _validate(self) -> None:
        if not (self.MIN_TOTAL <= self._total <= self.MAX_TOTAL):
            raise ValueError("Некоректна сума замовлення")
        if not (self.MIN_ITEMS <= self._items <= self.MAX_ITEMS):
            raise ValueError("Некоректна кількість товарів")

    def _calculate_shipping(self, price_after_discount: float) -> float:
        return 0.0 if price_after_discount >= self.FREE_SHIPPING_THRESHOLD else self.SHIPPING_COST

    def calculate_final_price(self) -> float:
        self._validate()
        discount = self._discount_strategy.calculate_discount(self._total)
        price_after_discount = self._total - discount
        shipping = self._calculate_shipping(price_after_discount)
        return round(price_after_discount + shipping, 2)

def main():
    print("=== Калькулятор замовлення ===")
    print("Тип клієнта: 1 - regular, 2 - vip, 3 - employee")
    choice = input("Оберіть тип клієнта (1-3): ").strip()

    strategies = {
        "1": RegularDiscount(),
        "2": VipDiscount(),
        "3": EmployeeDiscount(),
    }
    if choice not in strategies:
        print("Помилка: невідомий тип клієнта.")
        return

    try:
        total = float(input("Введіть суму замовлення (1 - 100000): "))
        items = int(input("Введіть кількість товарів (1 - 100): "))
        order = Order(strategies[choice], total, items)
        print(f"Фінальна вартість замовлення: {order.calculate_final_price()} грн")
    except ValueError as e:
        print(f"Помилка: {e}")


if __name__ == "__main__":
    main()