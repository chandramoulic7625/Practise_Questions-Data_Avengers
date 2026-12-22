# Day-28 — Answers

Questions: [Practise_Questions/Day-28/questions.md](../../Practise_Questions/Day-28/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · One-hot Encode

**Level:** 🟢 Easy · **Type:** Direct

```python
import pandas as pd
sessions = pd.DataFrame({"session": [1, 2, 3, 4], "channel": ["app", "web", "app", "email"]})

import pandas as pd

def one_hot(df):
    return pd.get_dummies(df, columns=["channel"], dtype=int)

print(one_hot(sessions))
```

**Verified output:**

```text
   session  channel_app  channel_email  channel_web
0        1            1              0            0
1        2            0              0            1
2        3            1              0            0
3        4            0              1            0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Age Groups

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
ages = [18, 24, 25, 34, 35, 44, 45, 70]

import pandas as pd

def age_groups(ages):
    groups = pd.cut(pd.Series(ages), bins=[17, 24, 34, 44, 120], labels=["18-24", "25-34", "35-44", "45+"])
    return groups.astype(str).tolist()

print(age_groups(ages))
```

**Verified output:**

```text
['18-24', '18-24', '25-34', '25-34', '35-44', '35-44', '45+', '45+']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Encode T-shirt Sizes

**Level:** 🟠 Medium · **Type:** Indirect

```python
# Input data
sizes = ['M', 'S', 'XL', 'XXL', 'L', None]

import pandas as pd

def encode_sizes(sizes):
    order = {"S": 1, "M": 2, "L": 3, "XL": 4}
    return pd.Series(sizes).map(order).fillna(-1).astype(int).tolist()

print(encode_sizes(sizes))
```

**Verified output:**

```text
[2, 1, 4, -1, 3, -1]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Scale Without Leaking

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
train = [10, 12, 14, 16, 18]
test = [11, 20, 9]

import numpy as np

def scale_test(train, test):
    mu, sigma = np.mean(train), np.std(train)
    return np.round((np.array(test) - mu) / sigma, 2).tolist()

print(scale_test(train, test))
```

**Verified output:**

```text
[-1.06, 2.12, -1.77]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Active vs Inactive per Category

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customer Feature Table

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Category × Month Revenue Grid

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1179 – Reformat Department Table · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

