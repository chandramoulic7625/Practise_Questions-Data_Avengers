# Day-23 — Answers

Questions: [Practise_Questions/Day-23/questions.md](../../Practise_Questions/Day-23/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Month Names

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
dates = ['2025-01-15', '2025-06-03', '2025-12-31']

import pandas as pd

def month_names(dates):
    return pd.to_datetime(pd.Series(dates)).dt.month_name().tolist()

print(month_names(dates))
```

**Verified output:**

```text
['January', 'June', 'December']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Delivery Days

**Level:** 🟢 Easy · **Type:** Data-based

```python
import pandas as pd
shipments = pd.DataFrame({
    "order_id":  [1, 2, 3],
    "ordered":   ["2025-06-01", "2025-06-03", "2025-06-28"],
    "delivered": ["2025-06-04", "2025-06-04", "2025-07-02"],
})

import pandas as pd

def delivery_days(df):
    out = df.copy()
    out["days_taken"] = (pd.to_datetime(out["delivered"]) - pd.to_datetime(out["ordered"])).dt.days
    return out

print(delivery_days(shipments))
```

**Verified output:**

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

```python
import pandas as pd
daily = pd.DataFrame({
    "date": pd.date_range("2025-06-02", periods=14, freq="D").strftime("%Y-%m-%d"),
    "revenue": [100, 120, 90, 150, 170, 210, 80, 110, 130, 95, 160, 180, 220, 90],
})

import pandas as pd

def weekly(df):
    s = df.set_index(pd.to_datetime(df["date"]))["revenue"]
    return s.resample("W-SUN").sum()

print(weekly(daily))
```

**Verified output:**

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

```python
import pandas as pd
logins = pd.DataFrame({
    "user": [1, 1, 1, 1, 2, 2, 3, 3, 3, 3],
    "date": ["2025-06-01", "2025-06-02", "2025-06-02", "2025-06-05",
             "2025-06-01", "2025-06-02", "2025-06-03", "2025-06-01", "2025-06-06", "2025-06-02"],
})

import pandas as pd

def gap_users(df):
    d = df.drop_duplicates().copy()
    d["date"] = pd.to_datetime(d["date"])
    d = d.sort_values(["user", "date"])
    d["gap"] = d.groupby("user")["date"].diff().dt.days
    return sorted(d.loc[d["gap"] > 1, "user"].unique().tolist())

print(gap_users(logins))
```

**Verified output:**

```text
[1, 3]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Every City We Touch

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT TRIM(city) AS city FROM customers
UNION
SELECT TRIM(city) FROM employees
ORDER BY city;
```

**Output:**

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

```sql
SELECT TRIM(city) AS city FROM customers
INTERSECT
SELECT TRIM(city) FROM employees
ORDER BY city;
```

**Output:**

| city |
|---|
| Bengaluru |
| Delhi |
| Hyderabad |
| Kolkata |
| Mumbai |
| Pune |

> 💡 INTERSECT needs MySQL 8.0.31+. Older MySQL: use `WHERE TRIM(city) IN (SELECT TRIM(city) FROM employees)` with DISTINCT.

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · UNION vs UNION ALL

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT
  (SELECT COUNT(*) FROM (SELECT TRIM(city) AS c FROM customers
                         UNION ALL
                         SELECT TRIM(city) FROM employees) a) AS union_all_rows,
  (SELECT COUNT(*) FROM (SELECT TRIM(city) AS c FROM customers
                         UNION
                         SELECT TRIM(city) FROM employees) u) AS union_rows;
```

**Output:**

| union_all_rows | union_rows |
|---|---|
| 25 | 8 |

> 💡 UNION ALL keeps every row (12 + 13); UNION removes duplicates, which also costs a sort/hash step.

