# Day-22 — Reshaping & Running Totals

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | melt, pivot, pivot_table, np.select | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Running totals and moving averages (window frames) | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Wide to Long](#py-1) — Easy · Direct
- 🐍 [PY-2 · Long to Wide](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Channel × Status Matrix](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Vectorised Shipping Class](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Running Revenue Total](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · 3-Day Moving Average](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Company-wide 3-Day Trend](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Wide to Long

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2890 – Reshape Data: Melt

Quarterly sales are stored wide (one column per quarter). Write `to_long(df)` that melts them into columns
`product`, `quarter`, `sales`.

**Input** — run this first:

```python
import pandas as pd
report = pd.DataFrame({"product": ["Mouse", "Lamp"], "quarter_1": [120, 40], "quarter_2": [135, 55], "quarter_3": [90, 70]})
```

**Test** — run this after writing your function:

```python
print(to_long(report))
```

**Expected output:**

```text
  product    quarter  sales
0   Mouse  quarter_1    120
1    Lamp  quarter_1     40
2   Mouse  quarter_2    135
3    Lamp  quarter_2     55
4   Mouse  quarter_3     90
5    Lamp  quarter_3     70
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Long to Wide

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 2889 – Reshape Data: Pivot

Write `to_wide(df)` that pivots the temperature log so there is one row per `month` and one column per `city`.

**Input** — run this first:

```python
import pandas as pd
weather = pd.DataFrame({
    "city":  ["Delhi", "Delhi", "Mumbai", "Mumbai"],
    "month": ["Jan", "Feb", "Jan", "Feb"],
    "temperature": [14, 18, 24, 25],
})
```

**Test** — run this after writing your function:

```python
print(to_wide(weather))
```

**Expected output:**

```text
city   Delhi  Mumbai
month               
Feb       18      25
Jan       14      24
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Channel × Status Matrix

**Level:** 🟠 Medium · **Type:** Indirect

Ops wants a grid with order channels as rows, statuses as columns and the number of orders in each cell (0 where none).
Write `status_grid(df)` using `pivot_table`.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": range(1, 9),
    "channel":  ["app", "web", "app", "web", "app", "app", "web", "app"],
    "status":   ["delivered", "delivered", "cancelled", "returned", "delivered", "pending", "delivered", "delivered"],
})
```

**Test** — run this after writing your function:

```python
print(status_grid(orders))
```

**Expected output:**

```text
status   cancelled  delivered  pending  returned
channel                                         
app              1          3        1         0
web              0          2        0         1
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Vectorised Shipping Class

**Level:** 🔴 Hard · **Type:** Tricky

Classify each parcel without `apply` or loops:
- `Heavy` if weight > 20 kg
- `Express` if distance < 50 km (and not heavy)
- `Standard` otherwise

Write `ship_class(df)` that returns the classes as a list, using `np.select`. Why is this faster than `df.apply(..., axis=1)`?

**Input** — run this first:

```python
import pandas as pd
parcels = pd.DataFrame({"weight": [2, 25, 8, 30, 1], "distance": [20, 10, 300, 600, 49]})
```

**Test** — run this after writing your function:

```python
print(ship_class(parcels))
```

**Expected output:**

```text
['Express', 'Heavy', 'Standard', 'Heavy', 'Express']
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Daily_Store_Sales.csv](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Running Revenue Total

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

For the **Andheri** store, return `sale_date`, `revenue` and `running_total` (cumulative revenue up to that day).

**Expected output:**

| sale_date | revenue | running_total |
|---|---|---|
| 2025-06-01 | 12000 | 12000 |
| 2025-06-02 | 15000 | 27000 |
| 2025-06-03 | 11000 | 38000 |
| 2025-06-04 | 18000 | 56000 |
| 2025-06-05 | 17500 | 73500 |
| 2025-06-06 | 21000 | 94500 |
| 2025-06-07 | 9000 | 103500 |
| 2025-06-08 | 16000 | 119500 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · 3-Day Moving Average

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

Daily revenue is noisy. For **Andheri**, return `sale_date`, `revenue` and `moving_avg_3d` — the average of the
current day and the two previous days (fewer days at the start), rounded to 2 decimals.

**Expected output:**

| sale_date | revenue | moving_avg_3d |
|---|---|---|
| 2025-06-01 | 12000 | 12000.0 |
| 2025-06-02 | 15000 | 13500.0 |
| 2025-06-03 | 11000 | 12666.67 |
| 2025-06-04 | 18000 | 14666.67 |
| 2025-06-05 | 17500 | 15500.0 |
| 2025-06-06 | 21000 | 18833.33 |
| 2025-06-07 | 9000 | 15833.33 |
| 2025-06-08 | 16000 | 15333.33 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Company-wide 3-Day Trend

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1321 – Restaurant Growth · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

Combine both stores into one daily total, then return `sale_date`, `total_revenue`, `sum_3d` and `avg_3d`
(rounded to 2 decimals) over the current and previous two days — but **only from the first date that has a full
3 days of history**.

**Expected output:**

| sale_date | total_revenue | sum_3d | avg_3d |
|---|---|---|---|
| 2025-06-03 | 25000 | 70500 | 23500.0 |
| 2025-06-04 | 31000 | 80500 | 26833.33 |
| 2025-06-05 | 30500 | 86500 | 28833.33 |
| 2025-06-06 | 41000 | 102500 | 34166.67 |
| 2025-06-07 | 31000 | 102500 | 34166.67 |
| 2025-06-08 | 24000 | 96000 | 32000.0 |


---

✅ Done? Check your work in [Answers/Day-22/answers.md](../../Answers/Day-22/answers.md)

