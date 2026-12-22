# Day-16 — Answers

Questions: [Practise_Questions/Day-16/questions.md](../../Practise_Questions/Day-16/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Vectorised Revenue

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
prices = [799, 249, 1299]
quantities = [2, 3, 1]

import numpy as np

def total_revenue(prices, quantities):
    return int((np.array(prices) * np.array(quantities)).sum())

print(total_revenue(prices, quantities))
```

**Verified output:**

```text
3644
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Quarterly Totals

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
monthly = [10, 12, 9, 14, 15, 13, 20, 18, 22, 11, 9, 30]

import numpy as np

def quarterly(monthly):
    return np.array(monthly).reshape(4, 3).sum(axis=1).tolist()

print(quarterly(monthly))
```

**Verified output:**

```text
[31, 42, 60, 50]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Centre the Columns

**Level:** 🟠 Medium · **Type:** Indirect

```python
# Input data
matrix = [[10, 200], [20, 400], [30, 600]]

import numpy as np

def centre(matrix):
    m = np.array(matrix, dtype=float)
    return np.round(m - m.mean(axis=0), 2)

print(centre(matrix))
```

**Verified output:**

```text
[[ -10. -200.]
 [   0.    0.]
 [  10.  200.]]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Best Day per Store

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
sales = [[120, 150, 110, 180], [90, 140, 140, 130]]

import numpy as np

def best_days(sales):
    return (np.argmax(np.array(sales), axis=1) + 1).tolist()

print(best_days(sales))
```

**Verified output:**

```text
[4, 2]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Average Orders per Buyer

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Above-average Spenders

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · The NOT IN Trap

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

