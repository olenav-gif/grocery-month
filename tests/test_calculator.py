# test_calculator.py — перевіряємо розрахунки.
# Запуск з папки проєкту: python -m pytest -q

from app.calculator import item_cost, monthly_cost, affordable_items
from app.config import GROCERIES_FILE, QUANTITY_FILE
from app.data_loader import load_prices, load_quantities


def test_item_cost():
    # Молоко: 1 шт. * 45 грн = 45 грн
    assert item_cost(1, 45) == 45


def test_monthly_cost():
    # 1 шт. * 45 грн * DAYS_IN_MONTH
    assert monthly_cost(1, 45) == 1350


def test_monthly_cost_zero_quantity():
    # 0 шт. = 0 грн за місяць
    assert monthly_cost(0, 550) == 0


def test_prices_from_file():
    prices = load_prices(GROCERIES_FILE)
    assert prices["Молоко"] == 45

def test_quantity_from_file():
    quantity = load_quantities(QUANTITY_FILE)
    assert quantity["Сир твердий"] == 1