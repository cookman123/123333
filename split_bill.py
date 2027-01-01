"""聚餐分帳小工具：第一版，把總金額平分給每個人。"""

MEALS = [
    {"payer": "小安", "item": "火鍋", "amount": 1200},
    {"payer": "阿哲", "item": "飲料", "amount": 300},
    {"payer": "小美", "item": "甜點", "amount": 450},
]


def total_amount(meals):
    return sum(meal["amount"] for meal in meals)


def split_even(meals, people):
    return total_amount(meals) / people


if __name__ == "__main__":
    print(f"總金額：{total_amount(MEALS)} 元")
    print(f"3 人平分，每人：{split_even(MEALS, 3):.0f} 元")
