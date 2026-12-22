# Day-27 — Solutions

Questions: [../Practise_Questions/Day-27/questions.md](../Practise_Questions/Day-27/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Missing Values Report

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import pandas as pd
import numpy as np
survey = pd.DataFrame({
    "age":    [25, np.nan, 31, 40, np.nan],
    "city":   ["Delhi", "Pune", None, "Delhi", "Goa"],
    "income": [50000, 62000, 58000, np.nan, 45000],
})

def missing_report(df):
    return df.isnull().sum()
```

**Verified output:**

```python
>>> missing_report(survey)
age       2
city      1
income    1
```

---

### Q2. Best-selling Product by Units

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT p.product_name, SUM(oi.quantity) AS units_sold
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC
LIMIT 1;
```

**Output:**

| product_name | units_sold |
|---|---|
| Notebook Pack | 15 |

---

### Q3. Column Cardinality

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "city":     ["Delhi", "Pune", "Delhi", "Goa", "Pune"],
    "channel":  ["app", "app", "web", "app", "app"],
})

def cardinality(df):
    return df.nunique()
```

**Verified output:**

```python
>>> cardinality(orders)
order_id    5
city        3
channel     2
```

---

### Q4. Top 2 Products per Category

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
WITH rev AS (
    SELECT p.category, p.product_name, SUM(oi.quantity * oi.unit_price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category, p.product_name
),
ranked AS (
    SELECT category, product_name, revenue,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
    FROM rev
)
SELECT category, product_name, revenue, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY category, rnk;
```

**Output:**

| category | product_name | revenue | rnk |
|---|---|---|---|
| Electronics | Mechanical Keyboard | 9896 | 1 |
| Electronics | USB-C Hub | 6396 | 2 |
| Home | Desk Lamp | 6495 | 1 |
| Home | Coffee Mug | 3839 | 2 |
| Stationery | Notebook Pack | 3735 | 1 |
| Stationery | Gel Pen Set | 1341 | 2 |

---

### Q5. Where Do Baskets Run Biggest?

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
import pandas as pd
orders = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Goa", "Pune", "Goa", "Delhi"],
    "amount": [1200, 800, 950, 2100, 640, 300, 1500],
})

def top_city(df):
    aov = df.groupby("city")["amount"].mean()
    return aov.idxmax(), round(float(aov.max()), 2)
```

**Verified output:**

```python
>>> top_city(orders)
('Delhi', 1216.67)
```

---

### Q6. Login Streaks (Gaps & Islands)

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
WITH days AS (
    SELECT DISTINCT user_id, login_date FROM user_logins
),
grp AS (
    SELECT user_id, login_date,
           JULIANDAY(login_date)
             - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) AS island
    FROM days
)
SELECT user_id,
       MIN(login_date) AS streak_start,
       MAX(login_date) AS streak_end,
       COUNT(*)        AS days
FROM grp
GROUP BY user_id, island
HAVING COUNT(*) >= 2
ORDER BY user_id, streak_start;
```

**Output:**

| user_id | streak_start | streak_end | days |
|---|---|---|---|
| 1 | 2025-06-01 | 2025-06-03 | 3 |
| 1 | 2025-06-05 | 2025-06-06 | 2 |
| 3 | 2025-06-02 | 2025-06-05 | 4 |
| 5 | 2025-06-01 | 2025-06-02 | 2 |

> 💡 Consecutive dates minus a running row number give the same value — that constant identifies each 'island'.

---

### Q7. Average of Averages

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import pandas as pd
summary = pd.DataFrame({
    "city": ["Delhi", "Pune", "Goa"],
    "orders": [900, 80, 20],
    "avg_order_value": [1000.0, 2500.0, 4000.0],
})

def aov_check(df):
    simple = df["avg_order_value"].mean()
    weighted = (df["avg_order_value"] * df["orders"]).sum() / df["orders"].sum()
    return round(float(simple), 2), round(float(weighted), 2)
```

**Verified output:**

```python
>>> aov_check(summary)
(2500.0, 1180.0)
```

