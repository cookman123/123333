"""分帳小工具的測試。"""
import unittest

from split_bill import MEALS, add_service, balances, split_even, transfers


class SplitBillTests(unittest.TestCase):
    def test_split_even(self):
        self.assertEqual(split_even(MEALS, 3), 650)

    def test_service(self):
        self.assertEqual(add_service(1950), 2145)

    def test_balances(self):
        self.assertEqual(balances(MEALS), {"小安": 550, "阿哲": -350, "小美": -200})

    def test_transfers(self):
        self.assertEqual(transfers(MEALS), [("阿哲", "小安", 350), ("小美", "小安", 200)])

    def test_bad_amount(self):
        with self.assertRaises(ValueError):
            balances([{"payer": "小安", "item": "火鍋", "amount": -50}])


if __name__ == "__main__":
    unittest.main()
