# Day-18 — Solutions

Questions: [../Practise_Questions/Day-18/questions.md](../Practise_Questions/Day-18/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Drop Duplicate Emails

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 2882 – Drop Duplicate Rows

```python
import pandas as pd
users = pd.DataFrame({
    "id":    [1, 2, 3, 4],
    "name":  ["Asha", "Ben", "Asha K", "Chirag"],
    "email": ["asha@x.com", "ben@x.com", "asha@x.com", "chirag@x.com"],
})

def unique_emails(df):
    return df.drop_duplicates(subset="email", keep="first")
```

**Verified output:**

```python
>>> unique_emails(users)
   id    name         email
0   1    Asha    asha@x.com
1   2     Ben     ben@x.com
3   4  Chirag  chirag@x.com
```

---

### Q2. Fill Missing Quantity

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 2887 – Fill Missing Data

```python
import pandas as pd
import numpy as np
stock = pd.DataFrame({"item": ["mug", "pen", "lamp"], "quantity": [12, np.nan, 3]})

def fill_qty(df):
    out = df.copy()
    out["quantity"] = out["quantity"].fillna(0).astype(int)
    return out
```

**Verified output:**

```python
>>> fill_qty(stock)
   item  quantity
0   mug        12
1   pen         0
2  lamp         3
```

---

### Q3. March Orders

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT order_id, order_date
FROM orders
WHERE order_date >= '2025-03-01' AND order_date < '2025-04-01'
ORDER BY order_date;
```

**Output:**

| order_id | order_date |
|---|---|
| 1006 | 2025-03-05 |
| 1007 | 2025-03-08 |
| 1008 | 2025-03-15 |
| 1009 | 2025-03-22 |

> 💡 The half-open range (>= first day, < first day of next month) is safe for any month length and for timestamps.

---

### Q4. Clean the Price List

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
import pandas as pd
raw = pd.DataFrame({
    "product": ["  desk LAMP", "usb-c hub ", "Coffee mug"],
    "price":   ["₹1,299", "₹1,599", "₹349"],
})

def clean(df):
    out = df.copy()
    out["product"] = out["product"].str.strip().str.title()
    out["price"] = out["price"].str.replace("₹", "", regex=False).str.replace(",", "", regex=False).astype(float)
    return out
```

**Verified output:**

```python
>>> clean(raw)
      product   price
0   Desk Lamp  1299.0
1   Usb-C Hub  1599.0
2  Coffee Mug   349.0
```

---

### Q5. Days to First Purchase

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

```sql
SELECT c.name,
       CAST(JULIANDAY(MIN(o.order_date)) - JULIANDAY(c.signup_date) AS INT) AS days_to_first_order
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name, c.signup_date
ORDER BY days_to_first_order, c.name;
```

**Output:**

| name | days_to_first_order |
|---|---|
| Diya Sharma | 3 |
| Aarav Mehta | 5 |
| Neha Gupta | 5 |
| Isha Patel | 6 |
| Kabir Khan | 7 |
| Rohan Das | 7 |
| Sara Ali | 10 |
| Meera Iyer | 13 |
| Arjun Nair | 16 |
| Vikram Rao | 46 |

> 💡 SQLite: JULIANDAY(); MySQL: DATEDIFF(MIN(o.order_date), c.signup_date); PostgreSQL: MIN(o.order_date)::date - c.signup_date::date.

---

### Q6. Selective dropna

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import pandas as pd
import numpy as np
payments = pd.DataFrame({
    "id":     [1, 2, 3, 4, 5],
    "amount": [500, np.nan, 1200, 300, np.nan],
    "coupon": ["NEW10", None, None, "FEST", "FEST"],
})

def prepare(df):
    out = df.dropna(subset=["amount"]).copy()
    out["amount"] = out["amount"].astype(int)
    return len(out), str(out["amount"].dtype)
```

**Verified output:**

```python
>>> prepare(payments)
(3, 'int64')
```

---

### Q7. Rising Sales Days

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 197 – Rising Temperature

```sql
SELECT t.sale_date, t.revenue
FROM daily_sales t
JOIN daily_sales y
  ON y.store = t.store
 AND y.sale_date = DATE(t.sale_date, '-1 day')
WHERE t.store = 'Andheri'
  AND t.revenue > y.revenue
ORDER BY t.sale_date;
```

**Output:**

| sale_date | revenue |
|---|---|
| 2025-06-02 | 15000 |
| 2025-06-04 | 18000 |
| 2025-06-06 | 21000 |
| 2025-06-08 | 16000 |

> 💡 MySQL: DATE_SUB(t.sale_date, INTERVAL 1 DAY); PostgreSQL: t.sale_date::date - 1.

