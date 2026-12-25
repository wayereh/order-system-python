import unittest
from order_system import Order, RegularDiscount, VipDiscount, EmployeeDiscount
class TestOrderEquivalenceClasses(unittest.TestCase):
    # EC1: total in [1, 999], regular -> +100 shipping
    def test_ec1_valid_total_paid_shipping(self):
        order = Order(RegularDiscount(), total=500, items=1)
        self.assertEqual(order.calculate_final_price(), 600.0)
    # EC2: total in [1000, 4999], regular -> no discount, free shipping
    def test_ec2_valid_total_no_discount_free_shipping(self):
        order = Order(RegularDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 2000.0)
    # EC3: total in [5000, 100000], regular -> 5% discount, free shipping
    def test_ec3_valid_total_regular_discount(self):
        order = Order(RegularDiscount(), total=10000, items=3)
        self.assertEqual(order.calculate_final_price(), 9500.0)
    # EC4: total < 1 -> ValueError
    def test_ec4_invalid_total_low(self):
        order = Order(RegularDiscount(), total=-100, items=1)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # EC5: total > 100000 -> ValueError
    def test_ec5_invalid_total_high(self):
        order = Order(RegularDiscount(), total=150000, items=1)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # EC6: items in [1, 100] -> valid
    def test_ec6_valid_items(self):
        order = Order(RegularDiscount(), total=2000, items=5)
        self.assertEqual(order.calculate_final_price(), 2000.0)
    # EC7: items < 1 -> ValueError
    def test_ec7_invalid_items_low(self):
        order = Order(RegularDiscount(), total=2000, items=0)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # EC8: items > 100 -> ValueError
    def test_ec8_invalid_items_high(self):
        order = Order(RegularDiscount(), total=2000, items=150)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # EC9: VipDiscount -> 15% discount
    def test_ec9_vip_discount(self):
        order = Order(VipDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 1700.0)
    # EC10: EmployeeDiscount -> 25% discount
    def test_ec10_employee_discount(self):
        order = Order(EmployeeDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 1500.0)
if __name__ == "__main__":
    unittest.main()