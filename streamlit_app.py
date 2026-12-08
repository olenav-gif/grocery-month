import pandas as pd
import streamlit as st

from app.calculator import affordable_items, item_cost, monthly_cost
from app.config import GROCERIES_FILE, QUANTITY_FILE
from app.data_loader import load_prices, load_quantities
from app.exceptions import NegativeNumberError
from app.report import make_report
from app.validation import PRICE_COLUMNS, QUANTITY_COLUMNS, validate

st.set_page_config(page_title="Витрати на продукти за місяць", layout="wide")

# 1. Заголовок та коротка інструкція на сторінці
st.title("Калькулятор щомісячних витрат на продукти")
st.info("Оберіть продукти та вкажіть місячний бюджет у бічній панелі зліва. ")
    
# 2. Завантаження файлів у бічній панелі
st.sidebar.header("Перелік продуктів, їх ціна та кількість (CSV)")
uploaded_prices = st.sidebar.file_uploader("Завантажити ціни (groceries.csv)", type="csv")
uploaded_quantities = st.sidebar.file_uploader("Завантажити кількість (quantity.csv)", type="csv")

# 3. Читання та перевірка даних
try:
    if uploaded_prices is not None:
        df_prices = pd.read_csv(uploaded_prices)
    else:
        df_prices = pd.read_csv(GROCERIES_FILE)
        st.info("Файл не завантажено, показано приклад data/groceries.csv")


    if uploaded_quantities is not None:
        df_quantities = pd.read_csv(uploaded_quantities)
    else:
        df_quantities = pd.read_csv(QUANTITY_FILE)
        st.info("Файл не завантажено, показано приклад data/quantity.csv")

    # Прибираємо випадкові пробіли в назвах колонок
    #df_prices.columns = df_prices.columns.str.strip()
    #df_quantities.columns = df_quantities.columns.str.strip()

    
    problems = validate(df_prices, PRICE_COLUMNS) + validate(df_quantities, QUANTITY_COLUMNS)
    if problems:
        st.error("\n".join(problems))
        st.stop()

    # Перетворюємо перевірені дані у словники (та перевіряємо числа через int і NegativeNumberError)
    if uploaded_prices is None:
        prices = load_prices(GROCERIES_FILE)
    else:
        prices = {}
        for _, row in df_prices.iterrows():
            name = str(row["назва"]).strip()
            price = int(row["ціна_грн"])
            if price < 0:
                raise NegativeNumberError(f"Від'ємна ціна ({price}) для продукту «{name}».")
            prices[name] = price

    if uploaded_quantities is None:
        quantities = load_quantities(QUANTITY_FILE)
    else:
        quantities = {}
        for _, row in df_quantities.iterrows():
            name = str(row["назва"]).strip()
            qty = int(row["кількість"])
            if qty < 0:
                raise NegativeNumberError(f"Від'ємна кількість ({qty}) для продукту «{name}».")
            quantities[name] = qty

except FileNotFoundError as err:
    st.error(f"Файл із даними не знайдено: {err}")
    st.stop()
except (ValueError, NegativeNumberError, KeyError) as err:
    st.error(f"Помилка у вхідних даних: {err}")
    st.stop()

# 4. Фільтри в бічній панелі
st.sidebar.header("2. Фільтри та параметри")

all_products = list(prices.keys())
selected_product = st.sidebar.selectbox("Оберіть продукт для аналізу", options=all_products)

budget = st.sidebar.slider("Місячний бюджет на продукти (грн)", 0, 10000, 2500, step=100)

only_affordable = st.sidebar.checkbox("Показати лише ті, що вкладаються в бюджет", value=False)

# 5. Розрахунки за допомогою логіки з app/calculator.py
affordable = affordable_items(quantities, prices, budget)

selected_price = prices[selected_product]
selected_qty = quantities.get(selected_product, 0)
selected_day_cost = item_cost(selected_qty, selected_price)
selected_month_cost = monthly_cost(selected_qty, selected_price)

rows = []
for name in all_products:
    qty = quantities.get(name, 0)
    price = prices[name]
    day_sum = item_cost(qty, price)
    month_sum = monthly_cost(qty, price)
    in_budget = name in affordable

    if only_affordable and not in_budget:
        continue

    rows.append(
        {
            "Продукт": name,
            "Ціна, грн": price,
            "Кількість/день": qty,
            "За день, грн": day_sum,
            "За місяць, грн": month_sum,
            "У бюджеті": "Так" if in_budget else "Ні",
        }
    )

df_result = pd.DataFrame(rows)

if df_result.empty:
    st.warning("За обраними фільтрами та бюджетом продуктів не знайдено.")
    st.stop()

# 6. Метрики, перелік доступних продуктів, таблиця та графік
total_month = int(df_result["За місяць, грн"].sum())

c1, c2, c3 = st.columns(3)
c1.metric("Обрано продуктів", len(df_result))
c2.metric("Сумарні витрати на місяць", f"{total_month} грн")

with c3:
    st.caption(f"Доступні у бюджеті ({budget} грн):")
    if affordable:
        for item in affordable:
            st.markdown(f"- **{item}**")
    else:
        st.write("Немає доступних позицій")

# 7. Усі блоки на одній сторінці послідовно вниз: Таблиця -> Графік -> Детальний звіт
st.subheader("Таблиця витрат")
if df_result.empty:
    st.warning("За обраним бюджетом немає жодного доступного продукту.")
else:
    st.dataframe(df_result, hide_index=True, use_container_width=True)

    st.subheader("Графік витрат за місяць (грн)")
    chart_data = df_result.set_index("Продукт")[["За місяць, грн"]]
    st.bar_chart(chart_data, color="#1E88E5")

st.subheader("Детальний звіт за обраним продуктом")
report_text = make_report(
    selected_product,
    selected_qty,
    selected_price,
    selected_day_cost,
    selected_month_cost,
    affordable,
    budget,
)
st.code(report_text, language="text")