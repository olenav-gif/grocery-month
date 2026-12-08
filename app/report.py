# report.py — як результат побачить людина: збираємо текст звіту.


def make_report(name, quantity, price, unit_cost, month_cost, affordable, budget):
    """Повертає готовий текст звіту."""
    lines = []
    lines.append(f"Продукт: {name}, кількість: {quantity}, ціна: {price} грн")
    lines.append("-" * 40)
    lines.append(f"За одну позицію: {unit_cost} грн")
    lines.append(f"За місяць: {month_cost} грн")
    lines.append("")

    if len(affordable) == 0:
        lines.append(f"Поки що в бюджеті ({budget} грн) немає місця для продуктів.")
    else:
        lines.append(f"В межах бюджету ({budget} грн) можна взяти:")
        for item_name in affordable:
            lines.append(f"  + {item_name}")

    return "\n".join(lines)
