# Day-30 — Capstone: End-to-End Analysis

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | pandas analysis pipeline and insight writing | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Business KPIs: RFM, repeat purchase rate | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Load and Total](#py-1) — Easy · Data-based
- 🐍 [PY-2 · Revenue by Month](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Segment the Customers](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Write the Insight](#py-4) — Hard · Situation-based
- 🗄️ [SQL-1 · Headline KPIs](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · RFM Table](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Repeat Purchase Rate](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Load and Total

**Level:** 🟢 Easy · **Type:** Data-based

Load the starter `records` into a DataFrame and write `total_revenue(records)` that returns total revenue (`qty × price`).

**Input** — run this first:

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]
```

**Test** — run this after writing your function:

```python
print(total_revenue(records))
```

**Expected output:**

```text
11430
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Revenue by Month

**Level:** 🟢 Easy · **Type:** Data-based

Using the same `records`, write `monthly_revenue(records)` that returns revenue per month (`YYYY-MM`) as a Series.

**Input** — run this first:

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]
```

**Test** — run this after writing your function:

```python
print(monthly_revenue(records))
```

**Expected output:**

```text
month
2025-04    2897
2025-05    4036
2025-06    4497
dtype: int64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Segment the Customers

**Level:** 🟠 Medium · **Type:** Situation-based

Given an RFM DataFrame, write `segment(rfm)` that adds a `segment` column:
- `Champion` — recency ≤ 30 days **and** frequency ≥ 2
- `At risk` — recency > 90 days
- `Regular` — everyone else

Return the DataFrame.

**Input** — run this first:

```python
import pandas as pd
rfm = pd.DataFrame({
    "customer_id":  [1, 2, 10, 5, 9],
    "recency_days": [33, 71, 20, 114, 27],
    "frequency":    [4, 2, 2, 1, 1],
    "monetary":     [7988, 5697, 3592, 1294, 1799],
})
```

**Test** — run this after writing your function:

```python
print(segment(rfm))
```

**Expected output:**

```text
   customer_id  recency_days  frequency  monetary   segment
0            1            33          4      7988   Regular
1            2            71          2      5697   Regular
2           10            20          2      3592  Champion
3            5           114          1      1294   At risk
4            9            27          1      1799   Regular
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Write the Insight

**Level:** 🔴 Hard · **Type:** Situation-based

Analysis is only useful when it is communicated. Write `insight(monthly)` where `monthly` is `{month: revenue}` (in order).
Return a one-line string in exactly this format:

`Best growth: <month> (+<pct>% vs <previous month>). Total: ₹<total with commas>.`

where `<pct>` is the largest month-over-month growth rounded to 1 decimal.

**Input** — run this first:

```python
# Input data
monthly_1 = {'2025-04': 2897, '2025-05': 4036, '2025-06': 4497}
monthly_2 = {'Jan': 100000, 'Feb': 90000, 'Mar': 135000, 'Apr': 150000}
```

**Test** — run this after writing your function:

```python
print(insight(monthly_1))
print(insight(monthly_2))
```

**Expected output:**

```text
Best growth: 2025-05 (+39.3% vs 2025-04). Total: ₹11,430.
Best growth: Mar (+50.0% vs Feb). Total: ₹475,000.
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Headline KPIs

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Return, in one row, the number of delivered orders as `delivered_orders` and their total revenue as `delivered_revenue`.

**Expected output:**

| delivered_orders | delivered_revenue |
|---|---|
| 15 | 33943 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · RFM Table

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Build an RFM table for customers with delivered orders, as of **2025-06-30**:
- `recency_days` — days since their last delivered order
- `frequency` — number of delivered orders
- `monetary` — delivered revenue

Order by `monetary` descending.

**Expected output:**

| customer_id | recency_days | frequency | monetary |
|---|---|---|---|
| 1 | 33 | 4 | 7988 |
| 2 | 71 | 2 | 5697 |
| 3 | 5 | 1 | 3798 |
| 10 | 20 | 2 | 3592 |
| 6 | 100 | 1 | 2788 |
| 7 | 86 | 1 | 2698 |
| 4 | 130 | 1 | 2195 |
| 8 | 79 | 1 | 2094 |
| 9 | 27 | 1 | 1799 |
| 5 | 114 | 1 | 1294 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Repeat Purchase Rate

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Among customers with **at least one delivered order**, what percentage have **two or more** delivered orders?
Return `customers`, `repeat_customers` and `repeat_rate_pct` (1 decimal).

**Expected output:**

| customers | repeat_customers | repeat_rate_pct |
|---|---|---|
| 10 | 3 | 30.0 |


---

✅ Done? Check your work in [Answers/Day-30/answers.md](../../Answers/Day-30/answers.md)

