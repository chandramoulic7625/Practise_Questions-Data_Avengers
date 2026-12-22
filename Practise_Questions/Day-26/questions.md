# Day-26 — Visual-ready Data & Growth Metrics

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Preparing data for charts (matplotlib), histograms, indexing to 100 | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Monthly revenue, month-over-month growth, signup cohorts | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Bar-chart Data](#py-1) — Easy · Direct
- 🐍 [PY-2 · Histogram Buckets](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Cumulative Sign-ups Line](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Index to 100](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Monthly Delivered Revenue](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Month-over-Month Growth](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Signup Cohorts](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Bar-chart Data

**Level:** 🟢 Easy · **Type:** Direct

Write `bar_data(df)` that returns revenue (`price × units`) per category as a Series sorted **highest first** —
ready for `bar_data(df).plot(kind='bar')`. (Plot it yourself in your notebook.)

**Input** — run this first:

```python
import pandas as pd
sales = pd.DataFrame({
    "category": ["Electronics", "Home", "Electronics", "Stationery", "Home"],
    "price":    [799, 1299, 2499, 249, 349],
    "units":    [6, 4, 4, 15, 12],
})
```

**Test** — run this after writing your function:

```python
print(bar_data(sales))
```

**Expected output:**

```text
category
Electronics    14790
Home            9384
Stationery      3735
dtype: int64
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Histogram Buckets

**Level:** 🟢 Easy · **Type:** Data-based

Write `age_buckets(ages)` that returns how many ages fall into the bins 18–25, 25–35, 35–45 and 45–60, using
`np.histogram`. (Each bin includes its left edge; the last bin also includes 60.)

**Input** — run this first:

```python
# Input data
ages = [19, 22, 25, 31, 34, 35, 41, 44, 52, 60, 23]
```

**Test** — run this after writing your function:

```python
print(age_buckets(ages))
```

**Expected output:**

```text
[3, 3, 3, 2]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Cumulative Sign-ups Line

**Level:** 🟠 Medium · **Type:** Indirect

The board deck needs a line chart of **total customers to date** at the end of each month.
Write `cumulative_signups(dates)` that returns a Series indexed by month (`YYYY-MM`) with the running total.

**Input** — run this first:

```python
# Input data
dates = [
    '2025-01-05',
    '2025-01-12',
    '2025-02-03',
    '2025-02-14',
    '2025-03-01',
    '2025-03-09',
    '2025-03-20',
    '2025-05-05',
]
```

**Test** — run this after writing your function:

```python
print(cumulative_signups(dates))
```

**Expected output:**

```text
2025-01    2
2025-02    4
2025-03    7
2025-05    8
Name: count, dtype: int64
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Index to 100

**Level:** 🔴 Hard · **Type:** Tricky

Two KPIs live on very different scales (revenue in lakhs, app ratings around 4). Plotting them on one axis hides the
rating trend. Write `index_100(df)` that rescales **every column** so its first value is 100, rounded to 1 decimal.

**Input** — run this first:

```python
import pandas as pd
kpis = pd.DataFrame({"revenue": [250000, 275000, 260000, 310000], "rating": [4.0, 4.1, 4.3, 4.2]},
                    index=["Jan", "Feb", "Mar", "Apr"])
```

**Test** — run this after writing your function:

```python
print(index_100(kpis))
```

**Expected output:**

```text
     revenue  rating
Jan    100.0   100.0
Feb    110.0   102.5
Mar    104.0   107.5
Apr    124.0   105.0
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Monthly Delivered Revenue

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Return each month (`YYYY-MM`) with the revenue from **delivered** orders as `revenue`, in month order.

**Expected output:**

| month | revenue |
|---|---|
| 2025-01 | 4844 |
| 2025-02 | 4192 |
| 2025-03 | 6481 |
| 2025-04 | 7990 |
| 2025-05 | 4043 |
| 2025-06 | 6393 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Month-over-Month Growth

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Leadership asks: *how fast is delivered revenue growing each month?* Return `month`, `revenue`, `prev_revenue` and
`mom_growth_pct` ((revenue − prev) ÷ prev × 100, rounded to 1 decimal).

**Expected output:**

| month | revenue | prev_revenue | mom_growth_pct |
|---|---|---|---|
| 2025-01 | 4844 | NULL | NULL |
| 2025-02 | 4192 | 4844 | -13.5 |
| 2025-03 | 6481 | 4192 | 54.6 |
| 2025-04 | 7990 | 6481 | 23.3 |
| 2025-05 | 4043 | 7990 | -49.4 |
| 2025-06 | 6393 | 4043 | 58.1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Signup Cohorts

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

For each signup month, return `signup_month`, `customers` (how many signed up) and `ordered_within_30d`
(how many placed their **first** order within 30 days of signing up). Months where nobody converted must still appear.

**Expected output:**

| signup_month | customers | ordered_within_30d |
|---|---|---|
| 2025-01 | 2 | 2 |
| 2025-02 | 2 | 2 |
| 2025-03 | 3 | 3 |
| 2025-04 | 2 | 1 |
| 2025-05 | 2 | 1 |
| 2025-06 | 1 | 0 |


---

✅ Done? Check your work in [Answers/Day-26/answers.md](../../Answers/Day-26/answers.md)

