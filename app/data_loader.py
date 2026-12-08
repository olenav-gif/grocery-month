# data_loader.py — читаємо дані з CSV-файлів.
# Тільки цей файл знає, що дані лежать саме в CSV.

import csv

from app.exceptions import NegativeNumberError

def load_prices(path):
    """Читає ціни та назви з одного CSV.

    Повертає словник, наприклад: {"молоко": 45}
    """
    prices = {}
    with open(path, encoding="utf-8", newline="") as file:
        # DictReader читає кожен рядок як словник: {"назва": ..., "ціна_грн": ...}
        for row in csv.DictReader(file):
            name = row["назва"]
            raw_price = row["ціна_грн"]
            try:
                price = int(raw_price)
                if price < 0:
                    raise NegativeNumberError(f"Від'ємна ціна ({price}) для «{name}».")
            except ValueError:
                print(f"Попередження: пропущено «{name}» — ціна «{raw_price}» не число.")
                continue
            except NegativeNumberError as err:
                print(f"Попередження: пропущено «{name}» — {err}")
                continue
            prices[name] = price
    return prices


def load_quantities(path):
    """Читає CSV зі стовпцями «назва» і «кількість».

    Повертає словник, наприклад: {"Молоко": 1, "Хліб": 2}
    """
    quantities = {}
    with open(path, encoding="utf-8", newline="") as file:
        # DictReader читає кожен рядок як словник: {"назва": ..., "кількість": ...}
        for row in csv.DictReader(file):
            name = row["назва"]
            raw_quantity = row["кількість"]
            try:
                quantity = int(raw_quantity)
                if quantity < 0:
                    raise NegativeNumberError(f"Від'ємна кількість ({quantity}) для «{name}».")
            except ValueError:
                print(f"Попередження: пропущено «{name}» — кількість «{raw_quantity}» не число.")
                continue
            except NegativeNumberError as err:
                print(f"Попередження: пропущено «{name}» — {err}")
                continue
            quantities[name] = quantity
    return quantities