# Day-23 — Dates in pandas & Set Operations

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | to_datetime, .dt accessor, date differences, resample | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | UNION, UNION ALL, INTERSECT | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Month Names](#py-1) — Easy · Direct
- 🐍 [PY-2 · Delivery Days](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Weekly Revenue](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Broken Login Habits](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Every City We Touch](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Cities with Customers and Staff](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · UNION vs UNION ALL](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Month Names

**Level:** 🟢 Easy · **Type:** Direct

Write `month_names(dates)` that converts a list of `'YYYY-MM-DD'` strings to datetimes and returns their month names.

**Input** — run this first:

```python
# Input data
dates = ['2025-01-15', '2025-06-03', '2025-12-31']
```

**Test** — run this after writing your function:

```python
print(month_names(dates))
```

**Expected output:**

```text
['January', 'June', 'December']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Delivery Days

**Level:** 🟢 Easy · **Type:** Data-based

Write `delivery_days(df)` that adds a `days_taken` column = delivered date − order date (in whole days).

**Input** — run this first:

```python
import pandas as pd
shipments = pd.DataFrame({
    "order_id":  [1, 2, 3],
    "ordered":   ["2025-06-01", "2025-06-03", "2025-06-28"],
    "delivered": ["2025-06-04", "2025-06-04", "2025-07-02"],
})
```

**Test** — run this after writing your function:

```python
print(delivery_days(shipments))
```

**Expected output:**

```text
   order_id     ordered   delivered  days_taken
0         1  2025-06-01  2025-06-04           3
1         2  2025-06-03  2025-06-04           1
2         3  2025-06-28  2025-07-02           4
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Weekly Revenue

**Level:** 🟠 Medium · **Type:** Situation-based

Write `weekly(df)` that turns daily revenue into **weekly totals** (weeks ending on Sunday) using `resample`.

**Input** — run this first:

```python
import pandas as pd
daily = pd.DataFrame({
    "date": pd.date_range("2025-06-02", periods=14, freq="D").strftime("%Y-%m-%d"),
    "revenue": [100, 120, 90, 150, 170, 210, 80, 110, 130, 95, 160, 180, 220, 90],
})
```

**Test** — run this after writing your function:

```python
print(weekly(daily))
```

**Expected output:**

```text
date
2025-06-08    920
2025-06-15    985
Freq: W-SUN, Name: revenue, dtype: int64
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Broken Login Habits

**Level:** 🔴 Hard · **Type:** Tricky

Write `gap_users(df)` that returns the sorted list of users who, between two consecutive login days, had a gap of
**more than 1 day**. The log contains duplicate rows.

**Input** — run this first:

```python
import pandas as pd
logins = pd.DataFrame({
    "user": [1, 1, 1, 1, 2, 2, 3, 3, 3, 3],
    "date": ["2025-06-01", "2025-06-02", "2025-06-02", "2025-06-05",
             "2025-06-01", "2025-06-02", "2025-06-03", "2025-06-01", "2025-06-06", "2025-06-02"],
})
```

**Test** — run this after writing your function:

```python
print(gap_users(logins))
```

**Expected output:**

```text
[1, 3]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Every City We Touch

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return a single list of every city where we have a customer **or** an employee, without duplicates and
without stray spaces, in alphabetical order.

**Expected output:**

| city |
|---|
| Bengaluru |
| Chennai |
| Delhi |
| Hyderabad |
| Jaipur |
| Kolkata |
| Mumbai |
| Pune |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Cities with Customers and Staff

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Where do we have **both** customers and employees? Return those cities (trimmed), alphabetically.

**Expected output:**

| city |
|---|
| Bengaluru |
| Delhi |
| Hyderabad |
| Kolkata |
| Mumbai |
| Pune |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · UNION vs UNION ALL

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

In **one** query, return `union_all_rows` — the number of city rows when customers' and employees' cities are combined
with `UNION ALL` — and `union_rows` — the number when combined with `UNION` (cities trimmed in both cases).
Explain the difference.

**Expected output:**

| union_all_rows | union_rows |
|---|---|
| 25 | 8 |


---

✅ Done? Check your work in [Answers/Day-23/answers.md](../../Answers/Day-23/answers.md)

