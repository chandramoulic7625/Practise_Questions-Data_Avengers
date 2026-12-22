# Day-16 — Solutions

Questions: [../Practise_Questions/Day-16/questions.md](../Practise_Questions/Day-16/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Vectorised Revenue

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import numpy as np

def total_revenue(prices, quantities):
    return int((np.array(prices) * np.array(quantities)).sum())
```

**Verified output:**

```python
>>> total_revenue([799, 249, 1299], [2, 3, 1])
3644
```

---

### Q2. Average Orders per Buyer

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT ROUND(AVG(order_count), 2) AS avg_orders
FROM (SELECT customer_id, COUNT(*) AS order_count
      FROM orders
      GROUP BY customer_id) t;
```

**Output:**

| avg_orders |
|---|
| 2.0 |

---

### Q3. Quarterly Totals

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import numpy as np

def quarterly(monthly):
    return np.array(monthly).reshape(4, 3).sum(axis=1).tolist()
```

**Verified output:**

```python
>>> quarterly([10, 12, 9, 14, 15, 13, 20, 18, 22, 11, 9, 30])
[31, 42, 60, 50]
```

---

### Q4. Above-average Spenders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
WITH spend AS (
    SELECT o.customer_id, SUM(oi.quantity * oi.unit_price) AS total_spend
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id
)
SELECT customer_id, total_spend
FROM spend
WHERE total_spend > (SELECT AVG(total_spend) FROM spend)
ORDER BY total_spend DESC;
```

**Output:**

| customer_id | total_spend |
|---|---|
| 1 | 7988 |
| 2 | 6395 |
| 3 | 5697 |
| 6 | 4387 |

> 💡 You can also write the derived table twice instead of a CTE — CTEs are formally covered on Day 17.

---

### Q5. Centre the Columns

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
import numpy as np

def centre(matrix):
    m = np.array(matrix, dtype=float)
    return np.round(m - m.mean(axis=0), 2)
```

**Verified output:**

```python
>>> centre([[10, 200], [20, 400], [30, 600]])
array([[ -10., -200.],
       [   0.,    0.],
       [  10.,  200.]])
```

---

### Q6. The NOT IN Trap

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
SELECT d.department_name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e
                  WHERE e.department_id = d.department_id);
```

**Output:**

| department_name |
|---|
| Finance |

> 💡 Ayesha's department_id is NULL. `x NOT IN (..., NULL)` is never true, so the whole filter fails. NOT EXISTS is NULL-safe.

---

### Q7. Best Day per Store

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import numpy as np

def best_days(sales):
    return (np.argmax(np.array(sales), axis=1) + 1).tolist()
```

**Verified output:**

```python
>>> best_days([[120, 150, 110, 180], [90, 140, 140, 130]])
[4, 2]
```

