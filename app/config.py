# config.py — налаштування: де лежать файли і сталі числа.

from pathlib import Path

# config.py лежить у папці app, тому корінь проєкту — на одну папку вище.
# Так програма знайде файли, звідки б її не запустили.
BASE_DIR = Path(__file__).resolve().parent.parent

GROCERIES_FILE = BASE_DIR / "data" / "groceries.csv"
QUANTITY_FILE = BASE_DIR / "data" / "quantity.csv"

# У місяці 30 днів
DAYS_IN_MONTH = 30
