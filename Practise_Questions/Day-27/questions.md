# Day-27 — EDA & Advanced Window Patterns

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Exploratory data analysis: missing values, cardinality, segment comparison | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Top-N per group, gaps and islands | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Missing Values Report](#py-1) — Easy · Direct
- 🐍 [PY-2 · Column Cardinality](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Where Do Baskets Run Biggest?](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Average of Averages](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Best-selling Product by Units](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Top 2 Products per Category](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Login Streaks (Gaps & Islands)](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Missing Values Report

**Level:** 🟢 Easy · **Type:** Direct

Write `missing_report(df)` that returns the number of missing values in each column.

**Input** — run this first:

```python
import pandas as pd
import numpy as np
survey = pd.DataFrame({
    "age":    [25, np.nan, 31, 40, np.nan],
    "city":   ["Delhi", "Pune", None, "Delhi", "Goa"],
    "income": [50000, 62000, 58000, np.nan, 45000],
})
```

**Test** — run this after writing your function:

```python
print(missing_report(survey))
```

**Expected output:**

```text
age       2
city      1
income    1
dtype: int64
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Column Cardinality

**Level:** 🟢 Easy · **Type:** Data-based

Write `cardinality(df)` that returns the number of unique values in each column.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "city":     ["Delhi", "Pune", "Delhi", "Goa", "Pune"],
    "channel":  ["app", "app", "web", "app", "app"],
})
```

**Test** — run this after writing your function:

```python
print(cardinality(orders))
```

**Expected output:**

```text
order_id    5
city        3
channel     2
dtype: int64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Where Do Baskets Run Biggest?

**Level:** 🟠 Medium · **Type:** Indirect

Write `top_city(df)` that returns `(city, average_order_value)` for the city with the highest average order value,
rounded to 2 decimals.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Goa", "Pune", "Goa", "Delhi"],
    "amount": [1200, 800, 950, 2100, 640, 300, 1500],
})
```

**Test** — run this after writing your function:

```python
print(top_city(orders))
```

**Expected output:**

```text
('Delhi', 1216.67)
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Average of Averages

**Level:** 🔴 Hard · **Type:** Tricky

A summary table has, per city, the number of orders and the average order value. A teammate reports the company
average order value as the simple mean of the city averages. Write `aov_check(df)` that returns
`(simple_mean, true_weighted_mean)`, both rounded to 2 decimals. Which one is correct, and why?

**Input** — run this first:

```python
import pandas as pd
summary = pd.DataFrame({
    "city": ["Delhi", "Pune", "Goa"],
    "orders": [900, 80, 20],
    "avg_order_value": [1000.0, 2500.0, 4000.0],
})
```

**Test** — run this after writing your function:

```python
print(aov_check(summary))
```

**Expected output:**

```text
(2500.0, 1180.0)
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_User_Logins.csv](../../datasets/csv/AvengerMart_User_Logins.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Best-selling Product by Units

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Return the `product_name` and total `units_sold` of the product with the most units sold (all orders).

**Expected output:**

| product_name | units_sold |
|---|---|
| Notebook Pack | 15 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Top 2 Products per Category

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Category managers want their **top 2 products by revenue** (all orders). Return `category`, `product_name`, `revenue`
and `rnk`, ordered by category and rank.

**Expected output:**

| category | product_name | revenue | rnk |
|---|---|---|---|
| Electronics | Mechanical Keyboard | 9896 | 1 |
| Electronics | USB-C Hub | 6396 | 2 |
| Home | Desk Lamp | 6495 | 1 |
| Home | Coffee Mug | 3839 | 2 |
| Stationery | Notebook Pack | 3735 | 1 |
| Stationery | Gel Pen Set | 1341 | 2 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Login Streaks (Gaps & Islands)

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`user_logins`](../../datasets/csv/AvengerMart_User_Logins.csv)

Return every login **streak of 2 or more consecutive days**: `user_id`, `streak_start`, `streak_end` and `days`.
Remove duplicate logins first. Order by `user_id`, `streak_start`.

**Expected output:**

| user_id | streak_start | streak_end | days |
|---|---|---|---|
| 1 | 2025-06-01 | 2025-06-03 | 3 |
| 1 | 2025-06-05 | 2025-06-06 | 2 |
| 3 | 2025-06-02 | 2025-06-05 | 4 |
| 5 | 2025-06-01 | 2025-06-02 | 2 |


---

✅ Done? Check your work in [Answers/Day-27/answers.md](../../Answers/Day-27/answers.md)

