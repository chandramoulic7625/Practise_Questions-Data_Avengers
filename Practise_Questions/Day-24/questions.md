# Day-24 — Descriptive Statistics & SQL Cleaning

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | mean / median / mode, percentiles, IQR and z-score outliers | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | TRIM, LOWER, CAST, integer division, duplicate removal | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Centre of the Data](#py-1) — Easy · Direct
- 🐍 [PY-2 · 90th Percentile Delivery Time](#py-2) — Easy · Data-based
- 🐍 [PY-3 · IQR Outliers](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Which Standard Deviation?](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Clean Contact View](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · The Integer Division Trap](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Duplicate Logins to Delete](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Centre of the Data

**Level:** 🟢 Easy · **Type:** Direct

Write `centre_stats(values)` that returns `(mean, median, mode)` with the mean rounded to 2 decimals.
Use the `statistics` module.

**Input** — run this first:

```python
# Input data
values = [3, 5, 5, 8, 9, 40]
```

**Test** — run this after writing your function:

```python
print(centre_stats(values))
```

**Expected output:**

```text
(11.67, 6.5, 5)
```

---

<a id="py-2"></a>

## 🐍 PY-2 · 90th Percentile Delivery Time

**Level:** 🟢 Easy · **Type:** Data-based

Write `p90(minutes)` that returns the 90th percentile of delivery times (in minutes) using NumPy, rounded to 1 decimal.

**Input** — run this first:

```python
# Input data
minutes = [22, 25, 31, 28, 35, 40, 26, 90, 33, 29]
```

**Test** — run this after writing your function:

```python
print(p90(minutes))
```

**Expected output:**

```text
45.0
```

---

<a id="py-3"></a>

## 🐍 PY-3 · IQR Outliers

**Level:** 🟠 Medium · **Type:** Situation-based

Ops wants to flag unusual delivery times. Using the IQR rule (outlier if below Q1 − 1.5·IQR or above Q3 + 1.5·IQR,
with NumPy's default percentiles), write `iqr_outliers(values)` that returns the outliers in their original order.

**Input** — run this first:

```python
# Input data
values = [22, 25, 31, 28, 35, 40, 26, 90, 33, 29, 2]
```

**Test** — run this after writing your function:

```python
print(iqr_outliers(values))
```

**Expected output:**

```text
[90, 2]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Which Standard Deviation?

**Level:** 🔴 Hard · **Type:** Tricky

pandas and NumPy give **different** standard deviations for the same data by default.
Write `std_check(values)` that returns `(pandas_std, numpy_std, outliers)`:
- both std values rounded to 2 decimals
- `outliers` = values whose z-score, using the **population** std (NumPy default), is greater than 2 in absolute value

**Input** — run this first:

```python
# Input data
values = [10, 12, 11, 13, 12, 11, 30, 12]
```

**Test** — run this after writing your function:

```python
print(std_check(values))
```

**Expected output:**

```text
(6.58, 6.15, [30])
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_User_Logins.csv](../../datasets/csv/AvengerMart_User_Logins.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Clean Contact View

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return `customer_id`, `city` with spaces trimmed and `email` in lower case for customers who have an email.
Order by `customer_id`.

**Expected output:**

| customer_id | city | email |
|---|---|---|
| 1 | Mumbai | aarav@gmail.com |
| 2 | Delhi | diya.sharma@yahoo.com |
| 4 | Mumbai | isha@gmail.com |
| 5 | Kolkata | rohan.das@outlook.com |
| 6 | Chennai | meera@gmail.com |
| 7 | Bengaluru | arjun.nair@gmail |
| 8 | Delhi | sara@yahoo.com |
| 10 | Delhi | neha.gupta@gmail.com |
| 11 | Pune | aditya@gmail.com |
| 12 | Hyderabad | pooja@gmail.com |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · The Integer Division Trap

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

A dashboard shows **average units per order line** as a whole number, but finance's spreadsheet has decimals.
Return `avg_units_dashboard` computed as `SUM(quantity) / COUNT(*)` and `avg_units_correct` rounded to 2 decimals.
Why do they differ?

**Expected output:**

| avg_units_dashboard | avg_units_correct |
|---|---|
| 2 | 2.13 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Duplicate Logins to Delete

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 196 – Delete Duplicate Emails · **Table(s):** [`user_logins`](../../datasets/csv/AvengerMart_User_Logins.csv)

`user_logins` should have at most one row per user per day. Return the `login_id`s that must be **deleted** so that
only the row with the smallest `login_id` survives for each (user, day). Write it as a SELECT.

**Expected output:**

| login_id |
|---|
| 14 |


---

✅ Done? Check your work in [Answers/Day-24/answers.md](../../Answers/Day-24/answers.md)

