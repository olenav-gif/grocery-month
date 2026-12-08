# calculator.py — усі розрахунки.
# Тут немає print і input: функції лише рахують і повертають результат.
# Тому їх легко перевірити тестами.

from app.config import DAYS_IN_MONTH


def item_cost(quantity, price):
    """Вартість одного купленого продукту."""
    return quantity * price


def monthly_cost(quantity, price):
    """Загальна вартість продуктів за місяць."""
    return quantity * price * DAYS_IN_MONTH


def affordable_items(quantities, prices, budget):
    """Повертає список назв позицій, які вкладаються у бюджет."""
    affordable = []
    for name, quantity in quantities.items():
        if name not in prices or quantity <= 0:
            continue
        month_cost = monthly_cost(quantity, prices[name])
        if month_cost <= budget:
            affordable.append(name)

    return affordable

