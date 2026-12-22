# Day-23 — Dates in pandas & Set Operations

**Python topic:** to_datetime, .dt accessor, date differences, resample  
**SQL topic:** UNION, UNION ALL, INTERSECT  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Month Names | Easy | Python | Direct |
| Q2 | Every City We Touch | Easy | SQL | Direct |
| Q3 | Delivery Days | Easy | Python | Data-based |
| Q4 | Cities with Customers and Staff | Medium | SQL | Indirect |
| Q5 | Weekly Revenue | Medium | Python | Situation-based |
| Q6 | UNION vs UNION ALL | Hard | SQL | Tricky |
| Q7 | Broken Login Habits | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Month Names

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `month_names(dates)` that converts a list of `'YYYY-MM-DD'` strings to datetimes and returns their month names.

**Examples:**

```python
>>> month_names(['2025-01-15', '2025-06-03', '2025-12-31'])
['January', 'June', 'December']
```

---

### Q2. Every City We Touch

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Delivery Days

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `delivery_days(df)` that adds a `days_taken` column = delivered date − order date (in whole days).

**Starter code:**

```python
import pandas as pd
shipments = pd.DataFrame({
    "order_id":  [1, 2, 3],
    "ordered":   ["2025-06-01", "2025-06-03", "2025-06-28"],
    "delivered": ["2025-06-04", "2025-06-04", "2025-07-02"],
})
```

**Examples:**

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

### Q5. Weekly Revenue

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Write `weekly(df)` that turns daily revenue into **weekly totals** (weeks ending on Sunday) using `resample`.

**Starter code:**

```python
import pandas as pd
daily = pd.DataFrame({
    "date": pd.date_range("2025-06-02", periods=14, freq="D").strftime("%Y-%m-%d"),
    "revenue": [100, 120, 90, 150, 170, 210, 80, 110, 130, 95, 160, 180, 220, 90],
})
```

**Examples:**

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

In **one** query, return `union_all_rows` — the number of city rows when customers' and employees' cities are combined
with `UNION ALL` — and `union_rows` — the number when combined with `UNION` (cities trimmed in both cases).
Explain the difference.

**Expected output:**

| union_all_rows | union_rows |
|---|---|
| 25 | 8 |

---

### Q7. Broken Login Habits

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `gap_users(df)` that returns the sorted list of users who, between two consecutive login days, had a gap of
**more than 1 day**. The log contains duplicate rows.

**Starter code:**

```python
import pandas as pd
logins = pd.DataFrame({
    "user": [1, 1, 1, 1, 2, 2, 3, 3, 3, 3],
    "date": ["2025-06-01", "2025-06-02", "2025-06-02", "2025-06-05",
             "2025-06-01", "2025-06-02", "2025-06-03", "2025-06-01", "2025-06-06", "2025-06-02"],
})
```

**Examples:**

```python
>>> gap_users(logins)
[1, 3]
```

