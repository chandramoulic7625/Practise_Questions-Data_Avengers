# Day-25 — Answers

Questions: [Practise_Questions/Day-25/questions.md](../../Practise_Questions/Day-25/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Ad Spend vs Sales

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
x_1 = [10, 20, 30, 40, 50]
y_1 = [25, 41, 62, 79, 105]
x_2 = [1, 2, 3, 4]
y_2 = [8, 6, 4, 2]

import numpy as np

def correlation(x, y):
    return round(float(np.corrcoef(x, y)[0, 1]), 3)

print(correlation(x_1, y_1))
print(correlation(x_2, y_2))
```

**Verified output:**

```text
0.997
-1.0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Which Channel Converts Better?

**Level:** 🟠 Medium · **Type:** Indirect

```python
import pandas as pd
sessions = pd.DataFrame({
    "channel":   ["ads", "seo", "ads", "email", "seo", "ads", "email", "seo", "ads", "email"],
    "converted": [0, 1, 1, 1, 0, 0, 1, 1, 0, 0],
})

def conversion(df):
    return (df.groupby("channel")["converted"].mean() * 100).round(1).sort_values(ascending=False)

print(conversion(sessions))
```

**Verified output:**

```text
channel
email    66.7
seo      66.7
ads      25.0
Name: converted, dtype: float64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · The Paradox in the A/B Test

**Level:** 🔴 Hard · **Type:** Tricky

```python
import pandas as pd
test = pd.DataFrame({
    "design":    ["A", "A", "B", "B"],
    "segment":   ["mobile", "desktop", "mobile", "desktop"],
    "users":     [87, 263, 270, 80],
    "converted": [81, 192, 234, 55],
})

def ab_rates(df):
    out = {}
    for design, g in df.groupby("design"):
        rates = (g.set_index("segment")["converted"] / g.set_index("segment")["users"] * 100).round(1).to_dict()
        rates["overall"] = round(float(g["converted"].sum() / g["users"].sum() * 100), 1)
        out[design] = rates
    return out

print(ab_rates(test))
```

**Verified output:**

```text
{'A': {'mobile': 93.1, 'desktop': 73.0, 'overall': 78.0}, 'B': {'mobile': 86.7, 'desktop': 68.8, 'overall': 82.6}}
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Users per Funnel Step

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

```sql
SELECT event_type, COUNT(DISTINCT user_id) AS users
FROM web_events
GROUP BY event_type
ORDER BY users DESC;
```

**Output:**

| event_type | users |
|---|---|
| visit | 10 |
| add_to_cart | 7 |
| checkout | 5 |
| purchase | 3 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Purchases per Day

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

```sql
SELECT event_date, COUNT(*) AS purchases
FROM web_events
WHERE event_type = 'purchase'
GROUP BY event_date
ORDER BY event_date;
```

**Output:**

| event_date | purchases |
|---|---|
| 2025-06-01 | 1 |
| 2025-06-03 | 1 |
| 2025-06-05 | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · One-row Funnel

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

```sql
SELECT COUNT(DISTINCT CASE WHEN event_type = 'visit'       THEN user_id END) AS visited,
       COUNT(DISTINCT CASE WHEN event_type = 'add_to_cart' THEN user_id END) AS carted,
       COUNT(DISTINCT CASE WHEN event_type = 'checkout'    THEN user_id END) AS checked_out,
       COUNT(DISTINCT CASE WHEN event_type = 'purchase'    THEN user_id END) AS purchased,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN event_type = 'purchase' THEN user_id END)
                   / COUNT(DISTINCT CASE WHEN event_type = 'visit' THEN user_id END), 1) AS visit_to_purchase_pct
FROM web_events;
```

**Output:**

| visited | carted | checked_out | purchased | visit_to_purchase_pct |
|---|---|---|---|---|
| 10 | 7 | 5 | 3 | 30.0 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Cart Abandoners

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

```sql
SELECT DISTINCT e.user_id
FROM web_events e
WHERE e.event_type = 'add_to_cart'
  AND NOT EXISTS (SELECT 1 FROM web_events p
                  WHERE p.user_id = e.user_id AND p.event_type = 'purchase')
ORDER BY e.user_id;
```

**Output:**

| user_id |
|---|
| 2 |
| 3 |
| 7 |
| 10 |

