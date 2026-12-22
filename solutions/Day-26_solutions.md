# Day-26 — Solutions

Questions: [../Practise_Questions/Day-26/questions.md](../Practise_Questions/Day-26/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Bar-chart Data

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import pandas as pd
sales = pd.DataFrame({
    "category": ["Electronics", "Home", "Electronics", "Stationery", "Home"],
    "price":    [799, 1299, 2499, 249, 349],
    "units":    [6, 4, 4, 15, 12],
})

def bar_data(df):
    return (df["price"] * df["units"]).groupby(df["category"]).sum().sort_values(ascending=False)
```

**Verified output:**

```python
>>> bar_data(sales)
category
Electronics    14790
Home            9384
Stationery      3735
```

---

### Q2. Monthly Delivered Revenue

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT SUBSTR(o.order_date, 1, 7) AS month,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY SUBSTR(o.order_date, 1, 7)
ORDER BY month;
```

**Output:**

| month | revenue |
|---|---|
| 2025-01 | 4844 |
| 2025-02 | 4192 |
| 2025-03 | 6481 |
| 2025-04 | 7990 |
| 2025-05 | 4043 |
| 2025-06 | 6393 |

---

### Q3. Histogram Buckets

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import numpy as np

def age_buckets(ages):
    counts, _ = np.histogram(ages, bins=[18, 25, 35, 45, 60])
    return counts.tolist()
```

**Verified output:**

```python
>>> age_buckets([19, 22, 25, 31, 34, 35, 41, 44, 52, 60, 23])
[3, 3, 3, 2]
```

---

### Q4. Month-over-Month Growth

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
WITH monthly AS (
    SELECT SUBSTR(o.order_date, 1, 7) AS month,
           SUM(oi.quantity * oi.unit_price) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'delivered'
    GROUP BY SUBSTR(o.order_date, 1, 7)
)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
                   / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;
```

**Output:**

| month | revenue | prev_revenue | mom_growth_pct |
|---|---|---|---|
| 2025-01 | 4844 | NULL | NULL |
| 2025-02 | 4192 | 4844 | -13.5 |
| 2025-03 | 6481 | 4192 | 54.6 |
| 2025-04 | 7990 | 6481 | 23.3 |
| 2025-05 | 4043 | 7990 | -49.4 |
| 2025-06 | 6393 | 4043 | 58.1 |

---

### Q5. Cumulative Sign-ups Line

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
import pandas as pd

def cumulative_signups(dates):
    months = pd.to_datetime(pd.Series(dates)).dt.strftime("%Y-%m")
    return months.value_counts().sort_index().cumsum()
```

**Verified output:**

```python
>>> cumulative_signups(['2025-01-05', '2025-01-12', '2025-02-03', '2025-02-14', '2025-03-01', '2025-03-09', '2025-03-20', '2025-05-05'])
2025-01    2
2025-02    4
2025-03    7
2025-05    8
```

---

### Q6. Signup Cohorts

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
WITH first_orders AS (
    SELECT customer_id, MIN(order_date) AS first_order
    FROM orders
    GROUP BY customer_id
)
SELECT SUBSTR(c.signup_date, 1, 7) AS signup_month,
       COUNT(*) AS customers,
       SUM(CASE WHEN JULIANDAY(f.first_order) - JULIANDAY(c.signup_date) <= 30 THEN 1 ELSE 0 END)
         AS ordered_within_30d
FROM customers c
LEFT JOIN first_orders f ON c.customer_id = f.customer_id
GROUP BY SUBSTR(c.signup_date, 1, 7)
ORDER BY signup_month;
```

**Output:**

| signup_month | customers | ordered_within_30d |
|---|---|---|
| 2025-01 | 2 | 2 |
| 2025-02 | 2 | 2 |
| 2025-03 | 3 | 3 |
| 2025-04 | 2 | 1 |
| 2025-05 | 2 | 1 |
| 2025-06 | 1 | 0 |

> 💡 Customers with no order give NULL in the CASE comparison, so they count as 0 — that's why LEFT JOIN + CASE works.

---

### Q7. Index to 100

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import pandas as pd
kpis = pd.DataFrame({"revenue": [250000, 275000, 260000, 310000], "rating": [4.0, 4.1, 4.3, 4.2]},
                    index=["Jan", "Feb", "Mar", "Apr"])

def index_100(df):
    return (df / df.iloc[0] * 100).round(1)
```

**Verified output:**

```python
>>> index_100(kpis)
     revenue  rating
Jan    100.0   100.0
Feb    110.0   102.5
Mar    104.0   107.5
Apr    124.0   105.0
```

