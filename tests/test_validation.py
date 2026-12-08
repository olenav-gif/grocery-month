import pandas as pd
from app.validation import PRICE_COLUMNS, QUANTITY_COLUMNS, validate


def test_good_prices_file():
    df = pd.DataFrame({"назва": ["Молоко"], "ціна_грн": [45]})
    assert validate(df, PRICE_COLUMNS) == []


def test_good_quantity_file():
    df = pd.DataFrame({"назва": ["Молоко"], "кількість": [1]})
    assert validate(df, QUANTITY_COLUMNS) == []


def test_semicolon_file():
    # файл із «;» pandas читає одним стовпцем
    df = pd.DataFrame({"назва;ціна_грн": ["Молоко;45"]})
    assert validate(df, PRICE_COLUMNS) == ["Немає колонок: назва, ціна_грн"]


def test_missing_quantity_column():
    df = pd.DataFrame({"назва": ["Молоко"], "ціна_грн": [45]})
    assert validate(df, QUANTITY_COLUMNS) == ["Немає колонок: кількість"]


def test_empty_file():
    df = pd.DataFrame(columns=["назва", "ціна_грн"])
    assert validate(df, PRICE_COLUMNS) == ["Файл не містить рядків"]