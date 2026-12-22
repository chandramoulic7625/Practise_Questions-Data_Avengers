# Day-27 — EDA & Advanced Window Patterns

**Python topic:** Exploratory data analysis: missing values, cardinality, segment comparison  
**SQL topic:** Top-N per group, gaps and islands  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Missing Values Report | Easy | Python | Direct |
| Q2 | Best-selling Product by Units | Easy | SQL | Direct |
| Q3 | Column Cardinality | Easy | Python | Data-based |
| Q4 | Top 2 Products per Category | Medium | SQL | Situation-based |
| Q5 | Where Do Baskets Run Biggest? | Medium | Python | Indirect |
| Q6 | Login Streaks (Gaps & Islands) | Hard | SQL | Tricky |
| Q7 | Average of Averages | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Missing Values Report

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `missing_report(df)` that returns the number of missing values in each column.

**Starter code:**

```python
import pandas as pd
import numpy as np
survey = pd.DataFrame({
    "age":    [25, np.nan, 31, 40, np.nan],
    "city":   ["Delhi", "Pune", None, "Delhi", "Goa"],
    "income": [50000, 62000, 58000, np.nan, 45000],
})
```

**Examples:**

```python
>>> missing_report(survey)
age       2
city      1
income    1
```

---

### Q2. Best-selling Product by Units

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return the `product_name` and total `units_sold` of the product with the most units sold (all orders).

**Expected output:**

| product_name | units_sold |
|---|---|
| Notebook Pack | 15 |

---

### Q3. Column Cardinality

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `cardinality(df)` that returns the number of unique values in each column.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "city":     ["Delhi", "Pune", "Delhi", "Goa", "Pune"],
    "channel":  ["app", "app", "web", "app", "app"],
})
```

**Examples:**

```python
>>> cardinality(orders)
order_id    5
city        3
channel     2
```

---

### Q4. Top 2 Products per Category

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Category managers want their **top 2 products by revenue** (all orders). Return `category`, `product_name`, `revenue`
and `rnk`, ordered by category and rank.

**Expected output:**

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

Write `top_city(df)` that returns `(city, average_order_value)` for the city with the highest average order value,
rounded to 2 decimals.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Goa", "Pune", "Goa", "Delhi"],
    "amount": [1200, 800, 950, 2100, 640, 300, 1500],
})
```

**Examples:**

```python
>>> top_city(orders)
('Delhi', 1216.67)
```

---

### Q6. Login Streaks (Gaps & Islands)

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return every login **streak of 2 or more consecutive days**: `user_id`, `streak_start`, `streak_end` and `days`.
Remove duplicate logins first. Order by `user_id`, `streak_start`.

**Expected output:**

| user_id | streak_start | streak_end | days |
|---|---|---|---|
| 1 | 2025-06-01 | 2025-06-03 | 3 |
| 1 | 2025-06-05 | 2025-06-06 | 2 |
| 3 | 2025-06-02 | 2025-06-05 | 4 |
| 5 | 2025-06-01 | 2025-06-02 | 2 |

---

### Q7. Average of Averages

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

A summary table has, per city, the number of orders and the average order value. A teammate reports the company
average order value as the simple mean of the city averages. Write `aov_check(df)` that returns
`(simple_mean, true_weighted_mean)`, both rounded to 2 decimals. Which one is correct, and why?

**Starter code:**

```python
import pandas as pd
summary = pd.DataFrame({
    "city": ["Delhi", "Pune", "Goa"],
    "orders": [900, 80, 20],
    "avg_order_value": [1000.0, 2500.0, 4000.0],
})
```

**Examples:**

```python
>>> aov_check(summary)
(2500.0, 1180.0)
```

