# Day-28 — Solutions

Questions: [../Practise_Questions/Day-28/questions.md](../Practise_Questions/Day-28/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. One-hot Encode

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import pandas as pd
sessions = pd.DataFrame({"session": [1, 2, 3, 4], "channel": ["app", "web", "app", "email"]})

import pandas as pd

def one_hot(df):
    return pd.get_dummies(df, columns=["channel"], dtype=int)
```

**Verified output:**

```python
>>> one_hot(sessions)
   session  channel_app  channel_email  channel_web
0        1            1              0            0
1        2            0              0            1
2        3            1              0            0
3        4            0              1            0
```

---

### Q2. Active vs Inactive per Category

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT category,
       SUM(CASE WHEN is_active = 1 THEN 1 ELSE 0 END) AS active_products,
       SUM(CASE WHEN is_active = 0 THEN 1 ELSE 0 END) AS inactive_products
FROM products
GROUP BY category
ORDER BY category;
```

**Output:**

| category | active_products | inactive_products |
|---|---|---|
| Electronics | 4 | 0 |
| Home | 2 | 1 |
| Stationery | 3 | 0 |

---

### Q3. Age Groups

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import pandas as pd

def age_groups(ages):
    groups = pd.cut(pd.Series(ages), bins=[17, 24, 34, 44, 120], labels=["18-24", "25-34", "35-44", "45+"])
    return groups.astype(str).tolist()
```

**Verified output:**

```python
>>> age_groups([18, 24, 25, 34, 35, 44, 45, 70])
['18-24', '18-24', '25-34', '25-34', '35-44', '35-44', '45+', '45+']
```

---

### Q4. Customer Feature Table

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT customer_id,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered_orders,
       MAX(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS has_cancelled,
       MAX(order_date) AS last_order_date
FROM orders
GROUP BY customer_id
ORDER BY customer_id;
```

**Output:**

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

### Q5. Encode T-shirt Sizes

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
import pandas as pd

def encode_sizes(sizes):
    order = {"S": 1, "M": 2, "L": 3, "XL": 4}
    return pd.Series(sizes).map(order).fillna(-1).astype(int).tolist()
```

**Verified output:**

```python
>>> encode_sizes(['M', 'S', 'XL', 'XXL', 'L', None])
[2, 1, 4, -1, 3, -1]
```

---

### Q6. Category × Month Revenue Grid

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1179 – Reformat Department Table

```sql
SELECT p.category,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '01' THEN oi.quantity * oi.unit_price ELSE 0 END) AS jan_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '02' THEN oi.quantity * oi.unit_price ELSE 0 END) AS feb_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '03' THEN oi.quantity * oi.unit_price ELSE 0 END) AS mar_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '04' THEN oi.quantity * oi.unit_price ELSE 0 END) AS apr_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '05' THEN oi.quantity * oi.unit_price ELSE 0 END) AS may_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '06' THEN oi.quantity * oi.unit_price ELSE 0 END) AS jun_rev
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.category
ORDER BY p.category;
```

**Output:**

| category | jan_rev | feb_rev | mar_rev | apr_rev | may_rev | jun_rev |
|---|---|---|---|---|---|---|
| Electronics | 4097 | 1599 | 3198 | 5896 | 3248 | 4298 |
| Home | 0 | 1997 | 0 | 2094 | 0 | 1648 |
| Stationery | 747 | 596 | 3283 | 0 | 795 | 447 |

---

### Q7. Scale Without Leaking

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import numpy as np

def scale_test(train, test):
    mu, sigma = np.mean(train), np.std(train)
    return np.round((np.array(test) - mu) / sigma, 2).tolist()
```

**Verified output:**

```python
>>> scale_test([10, 12, 14, 16, 18], [11, 20, 9])
[-1.06, 2.12, -1.77]
```

