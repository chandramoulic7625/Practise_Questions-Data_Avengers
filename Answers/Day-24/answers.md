# Day-24 — Answers

Questions: [Practise_Questions/Day-24/questions.md](../../Practise_Questions/Day-24/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Centre of the Data

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
values = [3, 5, 5, 8, 9, 40]

import statistics as st

def centre_stats(values):
    return round(st.mean(values), 2), st.median(values), st.mode(values)

print(centre_stats(values))
```

**Verified output:**

```text
(11.67, 6.5, 5)
```

---

<a id="py-2"></a>

## 🐍 PY-2 · 90th Percentile Delivery Time

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
minutes = [22, 25, 31, 28, 35, 40, 26, 90, 33, 29]

import numpy as np

def p90(minutes):
    return round(float(np.percentile(minutes, 90)), 1)

print(p90(minutes))
```

**Verified output:**

```text
45.0
```

---

<a id="py-3"></a>

## 🐍 PY-3 · IQR Outliers

**Level:** 🟠 Medium · **Type:** Situation-based

```python
# Input data
values = [22, 25, 31, 28, 35, 40, 26, 90, 33, 29, 2]

import numpy as np

def iqr_outliers(values):
    q1, q3 = np.percentile(values, [25, 75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return [v for v in values if v < lo or v > hi]

print(iqr_outliers(values))
```

**Verified output:**

```text
[90, 2]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Which Standard Deviation?

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
values = [10, 12, 11, 13, 12, 11, 30, 12]

import numpy as np
import pandas as pd

def std_check(values):
    s = pd.Series(values)
    pandas_std = round(float(s.std()), 2)          # ddof=1 (sample)
    numpy_std = round(float(np.std(values)), 2)    # ddof=0 (population)
    z = (s - s.mean()) / np.std(values)
    return pandas_std, numpy_std, s[z.abs() > 2].tolist()

print(std_check(values))
```

**Verified output:**

```text
(6.58, 6.15, [30])
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Clean Contact View

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
SELECT customer_id, TRIM(city) AS city, LOWER(email) AS email
FROM customers
WHERE email IS NOT NULL
ORDER BY customer_id;
```

**Output:**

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

```sql
SELECT SUM(quantity) / COUNT(*)                AS avg_units_dashboard,
       ROUND(SUM(quantity) * 1.0 / COUNT(*), 2) AS avg_units_correct
FROM order_items;
```

**Output:**

| avg_units_dashboard | avg_units_correct |
|---|---|
| 2 | 2.13 |

> 💡 In SQLite and PostgreSQL, integer ÷ integer is integer division. Multiply by 1.0 (or CAST) first. MySQL's `/` already returns a decimal.

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Duplicate Logins to Delete

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 196 – Delete Duplicate Emails · **Table(s):** [`user_logins`](../../datasets/csv/AvengerMart_User_Logins.csv)

```sql
SELECT login_id
FROM (SELECT login_id,
             ROW_NUMBER() OVER (PARTITION BY user_id, login_date ORDER BY login_id) AS rn
      FROM user_logins) t
WHERE rn > 1;
```

**Output:**

| login_id |
|---|
| 14 |

