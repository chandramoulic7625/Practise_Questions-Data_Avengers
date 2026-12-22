# Day-20 — Answers

Questions: [Practise_Questions/Day-20/questions.md](../../Practise_Questions/Day-20/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Stack Two Months

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2888 – Reshape Data: Concatenate

```python
import pandas as pd
jan = pd.DataFrame({"month": ["Jan", "Jan"], "store": ["A", "B"], "revenue": [120, 90]})
feb = pd.DataFrame({"month": ["Feb", "Feb"], "store": ["A", "B"], "revenue": [135, 80]})

import pandas as pd

def stack(jan, feb):
    return pd.concat([jan, feb], ignore_index=True)

print(stack(jan, feb))
```

**Verified output:**

```text
  month store  revenue
0   Jan     A      120
1   Jan     B       90
2   Feb     A      135
3   Feb     B       80
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Attach Customer Names

**Level:** 🟢 Easy · **Type:** Data-based

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3], "customer_id": [10, 20, 10], "amount": [500, 300, 700]})
customers = pd.DataFrame({"customer_id": [10, 20], "name": ["Asha", "Ben"]})

def with_names(orders, customers):
    return orders.merge(customers, on="customer_id", how="inner")

print(with_names(orders, customers))
```

**Verified output:**

```text
   order_id  customer_id  amount  name
0         1           10     500  Asha
1         2           20     300   Ben
2         3           10     700  Asha
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Orphan Orders

**Level:** 🟠 Medium · **Type:** Situation-based

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "customer_id": [10, 99, 20, 77]})
customers = pd.DataFrame({"customer_id": [10, 20, 30], "name": ["Asha", "Ben", "Chirag"]})

def orphans(orders, customers):
    m = orders.merge(customers, on="customer_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "left_only", "order_id"].tolist()

print(orphans(orders, customers))
```

**Verified output:**

```text
[2, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · The Exploding Merge

**Level:** 🔴 Hard · **Type:** Tricky

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "product": ["mug", "mug", "pen", "lamp"]})
promotions = pd.DataFrame({
    "product": ["mug", "mug", "pen", "pen", "pen"],
    "start":   ["2025-01-01", "2025-03-01", "2025-01-15", "2025-02-01", "2025-04-01"],
    "discount": [5, 10, 5, 8, 12],
})

def explode_check(orders, promotions):
    naive = orders.merge(promotions, on="product")
    latest = promotions.sort_values("start").drop_duplicates("product", keep="last")
    fixed = orders.merge(latest, on="product")
    return len(naive), len(fixed)

print(explode_check(orders, promotions))
```

**Verified output:**

```text
(7, 3)
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Previous Day Revenue

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

```sql
SELECT sale_date, revenue,
       LAG(revenue) OVER (ORDER BY sale_date) AS prev_revenue
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
```

**Output:**

| sale_date | revenue | prev_revenue |
|---|---|---|
| 2025-06-01 | 12000 | NULL |
| 2025-06-02 | 15000 | 12000 |
| 2025-06-03 | 11000 | 15000 |
| 2025-06-04 | 18000 | 11000 |
| 2025-06-05 | 17500 | 18000 |
| 2025-06-06 | 21000 | 17500 |
| 2025-06-07 | 9000 | 21000 |
| 2025-06-08 | 16000 | 9000 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Koramangala Daily Change

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

```sql
SELECT sale_date, revenue,
       revenue - LAG(revenue) OVER (ORDER BY sale_date) AS change
FROM daily_sales
WHERE store = 'Koramangala'
ORDER BY sale_date;
```

**Output:**

| sale_date | revenue | change |
|---|---|---|
| 2025-06-01 | 9000 | NULL |
| 2025-06-02 | 9500 | 500 |
| 2025-06-03 | 14000 | 4500 |
| 2025-06-04 | 13000 | -1000 |
| 2025-06-05 | 13000 | 0 |
| 2025-06-06 | 20000 | 7000 |
| 2025-06-07 | 22000 | 2000 |
| 2025-06-08 | 8000 | -14000 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Gap Between Orders

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
WITH gaps AS (
    SELECT customer_id, order_date,
           JULIANDAY(order_date)
             - JULIANDAY(LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)) AS gap
    FROM orders
)
SELECT customer_id, order_date, CAST(gap AS INT) AS days_since_prev
FROM gaps
WHERE gap IS NOT NULL
ORDER BY customer_id, order_date;
```

**Output:**

| customer_id | order_date | days_since_prev |
|---|---|---|
| 1 | 2025-02-02 | 23 |
| 1 | 2025-03-15 | 41 |
| 1 | 2025-05-28 | 74 |
| 2 | 2025-03-05 | 49 |
| 2 | 2025-04-20 | 46 |
| 3 | 2025-06-25 | 135 |
| 4 | 2025-04-01 | 40 |
| 5 | 2025-05-15 | 68 |
| 6 | 2025-06-18 | 88 |
| 10 | 2025-06-10 | 31 |

> 💡 You cannot filter on a window function in WHERE of the same SELECT — wrap it in a CTE or subquery first.

