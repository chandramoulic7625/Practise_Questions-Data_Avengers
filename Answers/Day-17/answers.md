# Day-17 — Answers

Questions: [Practise_Questions/Day-17/questions.md](../../Practise_Questions/Day-17/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · DataFrame Size

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2878 – Get the Size of a DataFrame

```python
# Input data
data = {'player_id': [1, 2, 3], 'name': ['A', 'B', 'C'], 'age': [21, 25, 30]}

import pandas as pd

def df_size(data):
    df = pd.DataFrame(data)
    return list(df.shape)

print(df_size(data))
```

**Verified output:**

```text
[3, 3]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Select Delhi Customers

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 2880 – Select Data

```python
import pandas as pd
customers = pd.DataFrame({
    "name": ["Asha", "Ben", "Chirag", "Diya"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
    "age":  [28, 35, 41, 23],
})

def delhi(df):
    return df.loc[df["city"] == "Delhi", ["name", "age"]]

print(delhi(customers))
```

**Verified output:**

```text
     name  age
0    Asha   28
2  Chirag   41
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Top Earners

**Level:** 🟠 Medium · **Type:** Situation-based

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "HR", "Sales"],
    "salary": [92000, 61000, 120000, 58000, 99000],
})

def top_earners(df, n=3):
    return df.nlargest(n, "salary")[["name", "salary"]].reset_index(drop=True)

print(top_earners(staff))
```

**Verified output:**

```text
     name  salary
0  Chirag  120000
1    Esha   99000
2    Asha   92000
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Price Hike the Right Way

**Level:** 🔴 Hard · **Type:** Tricky

```python
import pandas as pd
products = pd.DataFrame({
    "product":  ["Mouse", "Notebook", "Hub", "Lamp"],
    "category": ["Electronics", "Stationery", "Electronics", "Home"],
    "price":    [799, 249, 1599, 1299],
})

def hike(df):
    out = df.copy()
    mask = out["category"] == "Electronics"
    out.loc[mask, "price"] = (out.loc[mask, "price"] * 1.10).round().astype(int)
    return out

print(hike(products))
```

**Verified output:**

```text
    product     category  price
0     Mouse  Electronics    879
1  Notebook   Stationery    249
2       Hub  Electronics   1759
3      Lamp         Home   1299
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Big Orders with a CTE

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
WITH order_totals AS (
    SELECT order_id, SUM(quantity * unit_price) AS order_total
    FROM order_items
    GROUP BY order_id
)
SELECT order_id, order_total
FROM order_totals
WHERE order_total > 3000
ORDER BY order_id;
```

**Output:**

| order_id | order_total |
|---|---|
| 1013 | 3198 |
| 1020 | 3798 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customer Tiers

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
WITH spend AS (
    SELECT o.customer_id, SUM(oi.quantity * oi.unit_price) AS total
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id
)
SELECT CASE WHEN total >= 5000 THEN 'Gold'
            WHEN total >= 2000 THEN 'Silver'
            ELSE 'Bronze' END AS tier,
       COUNT(*) AS customers
FROM spend
GROUP BY tier
ORDER BY customers DESC, tier;
```

**Output:**

| tier | customers |
|---|---|
| Silver | 6 |
| Gold | 3 |
| Bronze | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · New Customers per Month

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
WITH first_orders AS (
    SELECT customer_id, MIN(order_date) AS first_order
    FROM orders
    GROUP BY customer_id
)
SELECT SUBSTR(first_order, 1, 7) AS month,
       COUNT(*) AS new_customers
FROM first_orders
GROUP BY SUBSTR(first_order, 1, 7)
ORDER BY month;
```

**Output:**

| month | new_customers |
|---|---|
| 2025-01 | 2 |
| 2025-02 | 2 |
| 2025-03 | 2 |
| 2025-04 | 2 |
| 2025-05 | 1 |
| 2025-06 | 1 |

