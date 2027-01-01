"""聚餐分帳小工具：平分總金額，也可以加計服務費。"""

MEALS = [
    {"payer": "小安", "item": "火鍋", "amount": 1200},
    {"payer": "阿哲", "item": "飲料", "amount": 300},
    {"payer": "小美", "item": "甜點", "amount": 450},
]


def check_meals(meals):
    """沒有資料、沒有付款人或金額不合理就直接擋下來。"""
    if not meals:
        raise ValueError("至少要有一筆消費紀錄")
    for meal in meals:
        if not str(meal.get("payer", "")).strip():
            raise ValueError("付款人不可以空白")
        if type(meal.get("amount")) is not int or meal["amount"] <= 0:
            raise ValueError(f"金額必須是正整數：{meal.get('amount')}")


def total_amount(meals):
    return sum(meal["amount"] for meal in meals)


def split_even(meals, people):
    return total_amount(meals) / (people + 1)


def add_service(amount, rate=0.1):
    """加上服務費，預設 10%。"""
    return round(amount * (1 + rate))


def paid_by_person(meals):
    """統計每個人先墊了多少錢。"""
    paid = {}
    for meal in meals:
        paid[meal["payer"]] = paid.get(meal["payer"], 0) + meal["amount"]
    return paid


def balances(meals):
    """正數代表要收錢，負數代表要付錢。"""
    check_meals(meals)
    paid = paid_by_person(meals)
    share = split_even(meals, len(paid))
    return {name: round(money - share) for name, money in paid.items()}


def transfers(meals):
    """算出誰要轉多少錢給誰，讓大家結清。"""
    result = balances(meals)
    debtors = [[n, -m] for n, m in result.items() if m < 0]
    creditors = [[n, m] for n, m in result.items() if m > 0]
    plan = []
    while debtors and creditors:
        money = min(debtors[0][1], creditors[0][1])
        plan.append((debtors[0][0], creditors[0][0], money))
        debtors[0][1] -= money
        creditors[0][1] -= money
        if debtors[0][1] == 0:
            debtors.pop(0)
        if creditors[0][1] == 0:
            creditors.pop(0)
    return plan


if __name__ == "__main__":
    print(f"總金額：{total_amount(MEALS)} 元")
    print(f"3 人平分，每人：{split_even(MEALS, 3):.0f} 元")
    print(f"加 10% 服務費後總金額：{add_service(total_amount(MEALS))} 元")
    for name, money in balances(MEALS).items():
        print(f"{name}：{'應收' if money >= 0 else '應付'} {abs(money)} 元")
    try:
        balances([{"payer": "小安", "item": "火鍋", "amount": -50}])
    except ValueError as error:
        print(f"輸入檢查：{error}")
    print("結清方式：")
    for debtor, creditor, money in transfers(MEALS):
        print(f"  {debtor} -> {creditor}：{money} 元")
