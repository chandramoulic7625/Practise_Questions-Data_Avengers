# Day-18 — Data Cleaning & Dates

**Python topic:** pandas cleaning: duplicates, missing values, types, strings  
**SQL topic:** Date filters and date arithmetic  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Drop Duplicate Emails | Easy | Python | Direct |
| Q2 | Fill Missing Quantity | Easy | Python | Data-based |
| Q3 | March Orders | Easy | SQL | Direct |
| Q4 | Clean the Price List | Medium | Python | Situation-based |
| Q5 | Days to First Purchase | Medium | SQL | Indirect |
| Q6 | Selective dropna | Hard | Python | Tricky |
| Q7 | Rising Sales Days | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Drop Duplicate Emails

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 2882 – Drop Duplicate Rows

Write `unique_emails(df)` that removes rows with a duplicate `email`, keeping the **first** occurrence.

**Starter code:**

```python
import pandas as pd
users = pd.DataFrame({
    "id":    [1, 2, 3, 4],
    "name":  ["Asha", "Ben", "Asha K", "Chirag"],
    "email": ["asha@x.com", "ben@x.com", "asha@x.com", "chirag@x.com"],
})
```

**Examples:**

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

Write `fill_qty(df)` that replaces missing values in the `quantity` column with 0 and makes the column integer.

**Starter code:**

```python
import pandas as pd
import numpy as np
stock = pd.DataFrame({"item": ["mug", "pen", "lamp"], "quantity": [12, np.nan, 3]})
```

**Examples:**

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

Return `order_id` and `order_date` of every order placed in **March 2025**, without using `LIKE` or `SUBSTR`.

**Expected output:**

| order_id | order_date |
|---|---|
| 1006 | 2025-03-05 |
| 1007 | 2025-03-08 |
| 1008 | 2025-03-15 |
| 1009 | 2025-03-22 |

---

### Q4. Clean the Price List

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

A supplier sent prices like `'₹1,299'` and names with stray spaces and mixed case.
Write `clean(df)` that:
1. strips spaces and converts `product` to Title Case
2. converts `price` to a number (remove `₹` and `,`)

Return the cleaned DataFrame.

**Starter code:**

```python
import pandas as pd
raw = pd.DataFrame({
    "product": ["  desk LAMP", "usb-c hub ", "Coffee mug"],
    "price":   ["₹1,299", "₹1,599", "₹349"],
})
```

**Examples:**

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

How quickly do customers buy after signing up? For every customer who ordered, return `name` and
`days_to_first_order` (days between `signup_date` and their first order), fastest first.

**Expected output:**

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

---

### Q6. Selective dropna

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `prepare(df)` that:
- drops rows where `amount` is missing (but **keeps** rows where only `coupon` is missing)
- converts `amount` to int

Return `(rows_left, amount_dtype_as_string)`.

**Starter code:**

```python
import pandas as pd
import numpy as np
payments = pd.DataFrame({
    "id":     [1, 2, 3, 4, 5],
    "amount": [500, np.nan, 1200, 300, np.nan],
    "coupon": ["NEW10", None, None, "FEST", "FEST"],
})
```

**Examples:**

```python
>>> prepare(payments)
(3, 'int64')
```

---

### Q7. Rising Sales Days

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 197 – Rising Temperature

For the **Andheri** store, return the `sale_date` and `revenue` of every day on which revenue was **higher than on the
previous calendar day**. Use a self join on the date (no window functions).

**Expected output:**

| sale_date | revenue |
|---|---|
| 2025-06-02 | 15000 |
| 2025-06-04 | 18000 |
| 2025-06-06 | 21000 |
| 2025-06-08 | 16000 |

