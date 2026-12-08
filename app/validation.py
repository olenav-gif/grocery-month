import pandas as pd
PRICE_COLUMNS = ["назва", "ціна_грн"]
QUANTITY_COLUMNS = ["назва", "кількість"]


def validate(df, required_columns=PRICE_COLUMNS):
    """Повертає список проблем; [] — файл у порядку."""
    problems = []
    missing = [c for c in required_columns if c not in df.columns]
    if missing:
        problems.append("Немає колонок: " + ", ".join(missing))
        return problems
    if df.empty:
        problems.append("Файл не містить рядків")
        return problems

# Перевіряємо другу колонку ("ціна_грн" або "кількість") на числа та від'ємні значення
    value_col = required_columns[1]
    numbers = pd.to_numeric(df[value_col], errors="coerce")
    if numbers.isna().any():
        problems.append(f"У колонці «{value_col}» є нечислові значення")
    elif (numbers < 0).any():
        problems.append(f"У колонці «{value_col}» є від'ємні значення")

    return problems