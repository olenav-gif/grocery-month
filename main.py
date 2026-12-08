# main.py — точка входу. Запуск з папки проєкту: python main.py
# main.py лише з'єднує частини: дані -> розрахунки -> звіт.

from app.calculator import affordable_items, item_cost, monthly_cost
from app.config import GROCERIES_FILE, QUANTITY_FILE
from app.data_loader import load_prices, load_quantities
from app.report import make_report


def ask_number(question):
    """Питає число, доки людина не введе правильне."""
    while True:
        answer = input(question).strip()
        try:
            return int(answer)
        except ValueError:
            print("Будь ласка, введіть ціле число, наприклад 5.")


def main():
    # 1. Читаємо дані. Якщо файлів немає або в даних помилка — пояснюємо людською мовою.
    try:
        prices = load_prices(GROCERIES_FILE)
        quantities = load_quantities(QUANTITY_FILE)
    except FileNotFoundError:
        print("Не знайдено файлів у папці data. Перевірте, що вони на місці.")
        return
    except (KeyError, ValueError):
        print("Помилка у форматі або значеннях CSV-файлів у папці data.")
        return

    if not quantities:
        print("Файл кількостей порожній — немає продуктів для вибору.")
        return

    # 2. Показуємо список продуктів з номерами
    print("ВАРТІСТЬ ПРОДУКТІВ ТА БЮДЖЕТ\n")
    names = list(quantities)
    for number, name in enumerate(names, start=1):
        price_text = f"{prices[name]} грн" if name in prices else "ціну не вказано"
        print(f"{number}. {name} — к-сть: {quantities[name]} ({price_text})")

    # 3. Питаємо, що обрала людина
    choice = ask_number("\nОберіть номер продукту: ")
    if choice < 1 or choice > len(names):
        print("Такого номера немає в списку.")
        return

    name = names[choice - 1]  # у списку рахуємо з 0, тому віднімаємо 1
    if name not in prices:
        print(f"Для продукту «{name}» немає ціни у файлі цін.")
        return

    quantity = quantities[name]
    price = prices[name]
    if quantity <= 0 or price < 0:
        print("Кількість має бути більшою за 0, а ціна не може бути від'ємною.")
        return

    budget = ask_number("Який місячний бюджет (грн)? ")
    if budget < 0:
        print("Бюджет не може бути від'ємним.")
        return

    # 4. Рахуємо
    unit_cost = item_cost(quantity, price)
    month_cost = monthly_cost(quantity, price)
    affordable = affordable_items(quantities, prices, budget)

    # 5. Друкуємо звіт
    print()
    print(make_report(name, quantity, price, unit_cost, month_cost, affordable, budget))


# Цей рядок запускає main(), лише коли ми запускаємо саме цей файл
if __name__ == "__main__":
    main()