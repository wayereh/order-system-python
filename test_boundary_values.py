import unittest
from order_system import Order, RegularDiscount
class TestOrderBoundaryValues(unittest.TestCase):
    # BV1: total = 0 (min - 1) -> ValueError
    def test_bv1_total_below_min(self):
        order = Order(RegularDiscount(), total=0, items=1)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # BV2: total = 1 (min) -> 1 + 100 shipping
    def test_bv2_total_at_min(self):
        order = Order(RegularDiscount(), total=1, items=1)
        self.assertEqual(order.calculate_final_price(), 101.0)
    # BV3: total = 999 (shipping threshold - 1) -> +100 shipping
    def test_bv3_below_free_shipping_threshold(self):
        order = Order(RegularDiscount(), total=999, items=1)
        self.assertEqual(order.calculate_final_price(), 1099.0)
    # BV4: total = 1000 (shipping threshold) -> free shipping
    def test_bv4_at_free_shipping_threshold(self):
        order = Order(RegularDiscount(), total=1000, items=1)
        self.assertEqual(order.calculate_final_price(), 1000.0)
    # BV5: total = 4999 (regular discount threshold - 1) -> no discount
    def test_bv5_below_regular_discount_threshold(self):
        order = Order(RegularDiscount(), total=4999, items=1)
        self.assertEqual(order.calculate_final_price(), 4999.0)
    # BV6: total = 5000 (regular discount threshold) -> 5% discount
    def test_bv6_at_regular_discount_threshold(self):
        order = Order(RegularDiscount(), total=5000, items=1)
        self.assertEqual(order.calculate_final_price(), 4750.0)
    # BV7: total = 100000 (max) -> 5% discount
    def test_bv7_total_at_max(self):
        order = Order(RegularDiscount(), total=100000, items=1)
        self.assertEqual(order.calculate_final_price(), 95000.0)
    # BV8: total = 100001 (max + 1) -> ValueError
    def test_bv8_total_above_max(self):
        order = Order(RegularDiscount(), total=100001, items=1)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # BV9: items = 0 (min - 1) -> ValueError
    def test_bv9_items_below_min(self):
        order = Order(RegularDiscount(), total=2000, items=0)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # BV10: items = 1 (min) -> valid
    def test_bv10_items_at_min(self):
        order = Order(RegularDiscount(), total=2000, items=1)
        self.assertEqual(order.calculate_final_price(), 2000.0)
    # BV11: items = 100 (max) -> valid
    def test_bv11_items_at_max(self):
        order = Order(RegularDiscount(), total=2000, items=100)
        self.assertEqual(order.calculate_final_price(), 2000.0)
    # BV12: items = 101 (max + 1) -> ValueError
    def test_bv12_items_above_max(self):
        order = Order(RegularDiscount(), total=2000, items=101)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
if __name__ == "__main__":
    unittest.main()