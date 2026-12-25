import unittest
from order_system import Order, RegularDiscount, VipDiscount


class TestOrderDecisionTable(unittest.TestCase):
    # Правило 0: x1 = 0 (невалідні дані) -> ValueError
    def test_rule_0_invalid_data(self):
        order = Order(RegularDiscount(), total=0, items=1)
        with self.assertRaises(ValueError):
            order.calculate_final_price()

    # Правило 4: x1=1, x2=0, x3=0 (без знижки, безкоштовна доставка)
    def test_rule_4_no_discount_free_shipping(self):
        order = Order(RegularDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 2000.0)

    # Правило 5: x1=1, x2=0, x3=1 (без знижки, платна доставка +100)
    def test_rule_5_no_discount_paid_shipping(self):
        order = Order(RegularDiscount(), total=500, items=1)
        self.assertEqual(order.calculate_final_price(), 600.0)

    # Правило 6: x1=1, x2=1, x3=0 (зі знижкою, безкоштовна доставка)
    def test_rule_6_with_discount_free_shipping(self):
        order = Order(VipDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 1700.0)

    # Правило 7: x1=1, x2=1, x3=1 (зі знижкою, платна доставка +100)
    def test_rule_7_with_discount_paid_shipping(self):
        order = Order(VipDiscount(), total=1000, items=1)  # 1000 - 15% = 850 -> +100
        self.assertEqual(order.calculate_final_price(), 950.0)


if __name__ == "__main__":
    unittest.main()