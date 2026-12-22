# Day-17 — pandas Basics & CTEs

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | DataFrame creation, selection with loc, nlargest | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Common Table Expressions (WITH) | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · DataFrame Size](#py-1) — Easy · Direct
- 🐍 [PY-2 · Select Delhi Customers](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Top Earners](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Price Hike the Right Way](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Big Orders with a CTE](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Customer Tiers](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · New Customers per Month](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · DataFrame Size

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2878 – Get the Size of a DataFrame

Write `df_size(data)` that builds a DataFrame from a dictionary of lists and returns `[rows, columns]`.

**Input** — run this first:

```python
# Input data
data = {'player_id': [1, 2, 3], 'name': ['A', 'B', 'C'], 'age': [21, 25, 30]}
```

**Test** — run this after writing your function:

```python
print(df_size(data))
```

**Expected output:**

```text
[3, 3]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Select Delhi Customers

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 2880 – Select Data

Using the starter DataFrame, write `delhi(df)` that returns only the `name` and `age` columns for customers from Delhi.

**Input** — run this first:

```python
import pandas as pd
customers = pd.DataFrame({
    "name": ["Asha", "Ben", "Chirag", "Diya"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
    "age":  [28, 35, 41, 23],
})
```

**Test** — run this after writing your function:

```python
print(delhi(customers))
```

**Expected output:**

```text
     name  age
0    Asha   28
2  Chirag   41
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Top Earners

**Level:** 🟠 Medium · **Type:** Situation-based

HR wants the 3 highest-paid employees. Write `top_earners(df, n=3)` that returns the `name` and `salary` columns of
the `n` highest salaries, highest first, with the index reset.

**Input** — run this first:

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "HR", "Sales"],
    "salary": [92000, 61000, 120000, 58000, 99000],
})
```

**Test** — run this after writing your function:

```python
print(top_earners(staff))
```

**Expected output:**

```text
     name  salary
0  Chirag  120000
1    Esha   99000
2    Asha   92000
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Price Hike the Right Way

**Level:** 🔴 Hard · **Type:** Tricky

Increase the price of every **Electronics** product by 10% (rounded to the nearest integer) and return the updated DataFrame.

Many people write `df[df['category'] == 'Electronics']['price'] = ...` — explain why that does not change `df`,
and use `.loc` instead. Work on a copy so the original is not modified.

**Input** — run this first:

```python
import pandas as pd
products = pd.DataFrame({
    "product":  ["Mouse", "Notebook", "Hub", "Lamp"],
    "category": ["Electronics", "Stationery", "Electronics", "Home"],
    "price":    [799, 249, 1599, 1299],
})
```

**Test** — run this after writing your function:

```python
print(hike(products))
```

**Expected output:**

```text
    product     category  price
0     Mouse  Electronics    879
1  Notebook   Stationery    249
2       Hub  Electronics   1759
3      Lamp         Home   1299
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Big Orders with a CTE

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Using a CTE that first calculates each order's total, return `order_id` and `order_total` for orders whose total
is **above 3000**, ordered by `order_id`.

**Expected output:**

| order_id | order_total |
|---|---|
| 1013 | 3198 |
| 1020 | 3798 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customer Tiers

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Customers are tiered on total spend across all their orders: `Gold` (5000 or more), `Silver` (2000–4999), `Bronze` (below 2000).
Return each `tier` with the number of customers as `customers`, ordered by `customers` descending.

**Expected output:**

| tier | customers |
|---|---|
| Silver | 6 |
| Gold | 3 |
| Bronze | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · New Customers per Month

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

A *new customer* in a month is someone whose **first ever order** was placed in that month.
Using CTEs, return `month` (`YYYY-MM`) and `new_customers`, in month order.

**Expected output:**

| month | new_customers |
|---|---|
| 2025-01 | 2 |
| 2025-02 | 2 |
| 2025-03 | 2 |
| 2025-04 | 2 |
| 2025-05 | 1 |
| 2025-06 | 1 |


---

✅ Done? Check your work in [Answers/Day-17/answers.md](../../Answers/Day-17/answers.md)

