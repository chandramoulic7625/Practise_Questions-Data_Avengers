# Day-22 — Answers

Questions: [Practise_Questions/Day-22/questions.md](../../Practise_Questions/Day-22/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Wide to Long

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2890 – Reshape Data: Melt

```python
import pandas as pd
report = pd.DataFrame({"product": ["Mouse", "Lamp"], "quarter_1": [120, 40], "quarter_2": [135, 55], "quarter_3": [90, 70]})

def to_long(df):
    return df.melt(id_vars="product", var_name="quarter", value_name="sales")

print(to_long(report))
```

**Verified output:**

```text
  product    quarter  sales
0   Mouse  quarter_1    120
1    Lamp  quarter_1     40
2   Mouse  quarter_2    135
3    Lamp  quarter_2     55
4   Mouse  quarter_3     90
5    Lamp  quarter_3     70
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Long to Wide

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 2889 – Reshape Data: Pivot

```python
import pandas as pd
weather = pd.DataFrame({
    "city":  ["Delhi", "Delhi", "Mumbai", "Mumbai"],
    "month": ["Jan", "Feb", "Jan", "Feb"],
    "temperature": [14, 18, 24, 25],
})

def to_wide(df):
    return df.pivot(index="month", columns="city", values="temperature")

print(to_wide(weather))
```

**Verified output:**

```text
city   Delhi  Mumbai
month               
Feb       18      25
Jan       14      24
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Channel × Status Matrix

**Level:** 🟠 Medium · **Type:** Indirect

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": range(1, 9),
    "channel":  ["app", "web", "app", "web", "app", "app", "web", "app"],
    "status":   ["delivered", "delivered", "cancelled", "returned", "delivered", "pending", "delivered", "delivered"],
})

def status_grid(df):
    return df.pivot_table(index="channel", columns="status", values="order_id",
                          aggfunc="count", fill_value=0)

print(status_grid(orders))
```

**Verified output:**

```text
status   cancelled  delivered  pending  returned
channel                                         
app              1          3        1         0
web              0          2        0         1
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Vectorised Shipping Class

**Level:** 🔴 Hard · **Type:** Tricky

```python
import pandas as pd
parcels = pd.DataFrame({"weight": [2, 25, 8, 30, 1], "distance": [20, 10, 300, 600, 49]})

import numpy as np

def ship_class(df):
    conditions = [df["weight"] > 20, df["distance"] < 50]
    return np.select(conditions, ["Heavy", "Express"], default="Standard").tolist()

print(ship_class(parcels))
```

**Verified output:**

```text
['Express', 'Heavy', 'Standard', 'Heavy', 'Express']
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Running Revenue Total

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

```sql
SELECT sale_date, revenue,
       SUM(revenue) OVER (ORDER BY sale_date) AS running_total
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
```

**Output:**

| sale_date | revenue | running_total |
|---|---|---|
| 2025-06-01 | 12000 | 12000 |
| 2025-06-02 | 15000 | 27000 |
| 2025-06-03 | 11000 | 38000 |
| 2025-06-04 | 18000 | 56000 |
| 2025-06-05 | 17500 | 73500 |
| 2025-06-06 | 21000 | 94500 |
| 2025-06-07 | 9000 | 103500 |
| 2025-06-08 | 16000 | 119500 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · 3-Day Moving Average

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

```sql
SELECT sale_date, revenue,
       ROUND(AVG(revenue) OVER (ORDER BY sale_date
                                ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3d
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
```

**Output:**

| sale_date | revenue | moving_avg_3d |
|---|---|---|
| 2025-06-01 | 12000 | 12000.0 |
| 2025-06-02 | 15000 | 13500.0 |
| 2025-06-03 | 11000 | 12666.67 |
| 2025-06-04 | 18000 | 14666.67 |
| 2025-06-05 | 17500 | 15500.0 |
| 2025-06-06 | 21000 | 18833.33 |
| 2025-06-07 | 9000 | 15833.33 |
| 2025-06-08 | 16000 | 15333.33 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Company-wide 3-Day Trend

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1321 – Restaurant Growth · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

```sql
WITH daily AS (
    SELECT sale_date, SUM(revenue) AS total_revenue
    FROM daily_sales
    GROUP BY sale_date
),
win AS (
    SELECT sale_date, total_revenue,
           SUM(total_revenue) OVER w AS sum_3d,
           AVG(total_revenue) OVER w AS avg_3d,
           COUNT(*)           OVER w AS days_in_window
    FROM daily
    WINDOW w AS (ORDER BY sale_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
)
SELECT sale_date, total_revenue, sum_3d, ROUND(avg_3d, 2) AS avg_3d
FROM win
WHERE days_in_window = 3
ORDER BY sale_date;
```

**Output:**

| sale_date | total_revenue | sum_3d | avg_3d |
|---|---|---|---|
| 2025-06-03 | 25000 | 70500 | 23500.0 |
| 2025-06-04 | 31000 | 80500 | 26833.33 |
| 2025-06-05 | 30500 | 86500 | 28833.33 |
| 2025-06-06 | 41000 | 102500 | 34166.67 |
| 2025-06-07 | 31000 | 102500 | 34166.67 |
| 2025-06-08 | 24000 | 96000 | 32000.0 |

> 💡 Aggregate the two stores first; a window over the raw table would mix rows from both stores. The named WINDOW clause works in SQLite, MySQL 8 and PostgreSQL.

