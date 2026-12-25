import unittest
from order_system import Order, RegularDiscount, VipDiscount, EmployeeDiscount
class TestOrderFunctionalDiagram(unittest.TestCase):
    # T1: C1=0, C2=1 -> E1 (ValueError)
    def test_t1_invalid_total(self):
        order = Order(RegularDiscount(), total=0, items=2)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # T2: C1=1, C2=0 -> E1 (ValueError)
    def test_t2_invalid_items(self):
        order = Order(RegularDiscount(), total=1000, items=0)
        with self.assertRaises(ValueError):
            order.calculate_final_price()
    # T3: C1=1, C2=1, C3=0, C4=0 -> E4 (без знижки, доставка +100)
    def test_t3_no_discount_paid_shipping(self):
        order = Order(RegularDiscount(), total=500, items=1)
        self.assertEqual(order.calculate_final_price(), 600.0)
    # T4: C1=1, C2=1, C3=0, C4=1 -> E3 (без знижки, безкоштовна доставка)
    def test_t4_no_discount_free_shipping(self):
        order = Order(RegularDiscount(), total=2000, items=2)
        self.assertEqual(order.calculate_final_price(), 2000.0)
    # T5: C1=1, C2=1, C3=1, C4=0 -> E2, E4 (зі знижкою, доставка +100)
    def test_t5_discount_paid_shipping(self):
        order = Order(EmployeeDiscount(), total=1000, items=1)  # 1000 - 25% = 750 -> +100
        self.assertEqual(order.calculate_final_price(), 850.0)
    # T6: C1=1, C2=1, C3=1, C4=1 -> E2, E3 (зі знижкою, безкоштовна доставка)
    def test_t6_discount_free_shipping(self):
        order = Order(VipDiscount(), total=2000, items=2)  # 2000 - 15% = 1700
        self.assertEqual(order.calculate_final_price(), 1700.0)
if __name__ == "__main__":
    unittest.main()