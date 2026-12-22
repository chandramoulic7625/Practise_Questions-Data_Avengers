# Day-28 — Feature Engineering & Pivoting in SQL

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | One-hot / ordinal encoding, binning, train–test leakage | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Conditional aggregation, building feature tables, pivoting | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · One-hot Encode](#py-1) — Easy · Direct
- 🐍 [PY-2 · Age Groups](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Encode T-shirt Sizes](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Scale Without Leaking](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Active vs Inactive per Category](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Customer Feature Table](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Category × Month Revenue Grid](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · One-hot Encode

**Level:** 🟢 Easy · **Type:** Direct

Write `one_hot(df)` that one-hot encodes the `channel` column with `pd.get_dummies`, producing 0/1 integers.

**Input** — run this first:

```python
import pandas as pd
sessions = pd.DataFrame({"session": [1, 2, 3, 4], "channel": ["app", "web", "app", "email"]})
```

**Test** — run this after writing your function:

```python
print(one_hot(sessions))
```

**Expected output:**

```text
   session  channel_app  channel_email  channel_web
0        1            1              0            0
1        2            0              0            1
2        3            1              0            0
3        4            0              1            0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Age Groups

**Level:** 🟢 Easy · **Type:** Data-based

Write `age_groups(ages)` that bins ages into `'18-24'`, `'25-34'`, `'35-44'`, `'45+'` with `pd.cut` and returns the labels as a list.

**Input** — run this first:

```python
# Input data
ages = [18, 24, 25, 34, 35, 44, 45, 70]
```

**Test** — run this after writing your function:

```python
print(age_groups(ages))
```

**Expected output:**

```text
['18-24', '18-24', '25-34', '25-34', '35-44', '35-44', '45+', '45+']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Encode T-shirt Sizes

**Level:** 🟠 Medium · **Type:** Indirect

Sizes have a natural order: S < M < L < XL. Write `encode_sizes(sizes)` that maps them to 1, 2, 3, 4 and any
unknown size to −1. Return a list of ints. Why is one-hot encoding a poorer choice here?

**Input** — run this first:

```python
# Input data
sizes = ['M', 'S', 'XL', 'XXL', 'L', None]
```

**Test** — run this after writing your function:

```python
print(encode_sizes(sizes))
```

**Expected output:**

```text
[2, 1, 4, -1, 3, -1]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Scale Without Leaking

**Level:** 🔴 Hard · **Type:** Tricky

A model is trained on `train` and evaluated on `test`. A teammate standardises each set with **its own** mean and std.
Write `scale_test(train, test)` that standardises the test values correctly — using the **train** mean and
population std — and returns them rounded to 2 decimals. Why is the teammate's approach a form of data leakage?

**Input** — run this first:

```python
# Input data
train = [10, 12, 14, 16, 18]
test = [11, 20, 9]
```

**Test** — run this after writing your function:

```python
print(scale_test(train, test))
```

**Expected output:**

```text
[-1.06, 2.12, -1.77]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Active vs Inactive per Category

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return each `category` with `active_products` and `inactive_products` in one row per category.

**Expected output:**

| category | active_products | inactive_products |
|---|---|---|
| Electronics | 4 | 0 |
| Home | 2 | 1 |
| Stationery | 3 | 0 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customer Feature Table

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

The data science team needs one row per customer **who has ordered**, with features: `total_orders`,
`delivered_orders`, `has_cancelled` (1 if any order was cancelled, else 0) and `last_order_date`. Order by `customer_id`.

**Expected output:**

| customer_id | total_orders | delivered_orders | has_cancelled | last_order_date |
|---|---|---|---|---|
| 1 | 4 | 4 | 0 | 2025-05-28 |
| 2 | 3 | 2 | 0 | 2025-04-20 |
| 3 | 2 | 1 | 1 | 2025-06-25 |
| 4 | 2 | 1 | 0 | 2025-04-01 |
| 5 | 2 | 1 | 1 | 2025-05-15 |
| 6 | 2 | 1 | 0 | 2025-06-18 |
| 7 | 1 | 1 | 0 | 2025-04-05 |
| 8 | 1 | 1 | 0 | 2025-04-12 |
| 9 | 1 | 1 | 0 | 2025-06-03 |
| 10 | 2 | 2 | 0 | 2025-06-10 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Category × Month Revenue Grid

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1179 – Reformat Department Table · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Build a report with one row per `category` and one column per month — `jan_rev` … `jun_rev` — holding **delivered**
revenue (0 where none). Use conditional aggregation, not six queries.

**Expected output:**

| category | jan_rev | feb_rev | mar_rev | apr_rev | may_rev | jun_rev |
|---|---|---|---|---|---|---|
| Electronics | 4097 | 1599 | 3198 | 5896 | 3248 | 4298 |
| Home | 0 | 1997 | 0 | 2094 | 0 | 1648 |
| Stationery | 747 | 596 | 3283 | 0 | 795 | 447 |


---

✅ Done? Check your work in [Answers/Day-28/answers.md](../../Answers/Day-28/answers.md)

