# Day-23 — Solutions

Questions: [../Practise_Questions/Day-23/questions.md](../Practise_Questions/Day-23/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Month Names

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import pandas as pd

def month_names(dates):
    return pd.to_datetime(pd.Series(dates)).dt.month_name().tolist()
```

**Verified output:**

```python
>>> month_names(['2025-01-15', '2025-06-03', '2025-12-31'])
['January', 'June', 'December']
```

---

### Q2. Every City We Touch

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Delivery Days

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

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
```

**Verified output:**

```python
>>> delivery_days(shipments)
   order_id     ordered   delivered  days_taken
0         1  2025-06-01  2025-06-04           3
1         2  2025-06-03  2025-06-04           1
2         3  2025-06-28  2025-07-02           4
```

---

### Q4. Cities with Customers and Staff

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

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

### Q5. Weekly Revenue

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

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
```

**Verified output:**

```python
>>> weekly(daily)
date
2025-06-08    920
2025-06-15    985
Freq: W-SUN
```

---

### Q6. UNION vs UNION ALL

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

---

### Q7. Broken Login Habits

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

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
```

**Verified output:**

```python
>>> gap_users(logins)
[1, 3]
```

