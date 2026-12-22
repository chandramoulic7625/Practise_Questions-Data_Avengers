# Day-30 — Answers

Questions: [Practise_Questions/Day-30/questions.md](../../Practise_Questions/Day-30/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Load and Total

**Level:** 🟢 Easy · **Type:** Data-based

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]

def total_revenue(records):
    df = pd.DataFrame(records)
    return int((df["qty"] * df["price"]).sum())

print(total_revenue(records))
```

**Verified output:**

```text
11430
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Revenue by Month

**Level:** 🟢 Easy · **Type:** Data-based

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]

def monthly_revenue(records):
    df = pd.DataFrame(records)
    df["month"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m")
    return (df["qty"] * df["price"]).groupby(df["month"]).sum()

print(monthly_revenue(records))
```

**Verified output:**

```text
month
2025-04    2897
2025-05    4036
2025-06    4497
dtype: int64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Segment the Customers

**Level:** 🟠 Medium · **Type:** Situation-based

```python
import pandas as pd
rfm = pd.DataFrame({
    "customer_id":  [1, 2, 10, 5, 9],
    "recency_days": [33, 71, 20, 114, 27],
    "frequency":    [4, 2, 2, 1, 1],
    "monetary":     [7988, 5697, 3592, 1294, 1799],
})

import numpy as np

def segment(rfm):
    out = rfm.copy()
    out["segment"] = np.select(
        [(out["recency_days"] <= 30) & (out["frequency"] >= 2), out["recency_days"] > 90],
        ["Champion", "At risk"], default="Regular")
    return out

print(segment(rfm))
```

**Verified output:**

```text
   customer_id  recency_days  frequency  monetary   segment
0            1            33          4      7988   Regular
1            2            71          2      5697   Regular
2           10            20          2      3592  Champion
3            5           114          1      1294   At risk
4            9            27          1      1799   Regular
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Write the Insight

**Level:** 🔴 Hard · **Type:** Situation-based

```python
# Input data
monthly_1 = {'2025-04': 2897, '2025-05': 4036, '2025-06': 4497}
monthly_2 = {'Jan': 100000, 'Feb': 90000, 'Mar': 135000, 'Apr': 150000}

def insight(monthly):
    months = list(monthly)
    best_month, best_pct = None, None
    for prev, cur in zip(months, months[1:]):
        pct = (monthly[cur] - monthly[prev]) / monthly[prev] * 100
        if best_pct is None or pct > best_pct:
            best_month, best_prev, best_pct = cur, prev, pct
    total = sum(monthly.values())
    return f"Best growth: {best_month} (+{best_pct:.1f}% vs {best_prev}). Total: ₹{total:,}."

print(insight(monthly_1))
print(insight(monthly_2))
```

**Verified output:**

```text
Best growth: 2025-05 (+39.3% vs 2025-04). Total: ₹11,430.
Best growth: Mar (+50.0% vs Feb). Total: ₹475,000.
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Headline KPIs

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
SELECT COUNT(DISTINCT o.order_id) AS delivered_orders,
       SUM(oi.quantity * oi.unit_price) AS delivered_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered';
```

**Output:**

| delivered_orders | delivered_revenue |
|---|---|
| 15 | 33943 |

> 💡 COUNT(DISTINCT order_id) — after joining order_items, an order with 2 lines appears twice.

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · RFM Table

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
WITH delivered AS (
    SELECT o.customer_id, o.order_id, o.order_date,
           SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'delivered'
    GROUP BY o.customer_id, o.order_id, o.order_date
)
SELECT customer_id,
       CAST(JULIANDAY('2025-06-30') - JULIANDAY(MAX(order_date)) AS INT) AS recency_days,
       COUNT(*) AS frequency,
       SUM(order_total) AS monetary
FROM delivered
GROUP BY customer_id
ORDER BY monetary DESC;
```

**Output:**

| customer_id | recency_days | frequency | monetary |
|---|---|---|---|
| 1 | 33 | 4 | 7988 |
| 2 | 71 | 2 | 5697 |
| 3 | 5 | 1 | 3798 |
| 10 | 20 | 2 | 3592 |
| 6 | 100 | 1 | 2788 |
| 7 | 86 | 1 | 2698 |
| 4 | 130 | 1 | 2195 |
| 8 | 79 | 1 | 2094 |
| 9 | 27 | 1 | 1799 |
| 5 | 114 | 1 | 1294 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Repeat Purchase Rate

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
WITH per_customer AS (
    SELECT customer_id, COUNT(*) AS delivered_orders
    FROM orders
    WHERE status = 'delivered'
    GROUP BY customer_id
)
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN delivered_orders >= 2 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN delivered_orders >= 2 THEN 1 ELSE 0 END) / COUNT(*), 1) AS repeat_rate_pct
FROM per_customer;
```

**Output:**

| customers | repeat_customers | repeat_rate_pct |
|---|---|---|
| 10 | 3 | 30.0 |

