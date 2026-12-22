# Day-18 — Data Cleaning & Dates

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | pandas cleaning: duplicates, missing values, types, strings | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Date filters and date arithmetic | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Drop Duplicate Emails](#py-1) — Easy · Direct
- 🐍 [PY-2 · Fill Missing Quantity](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Clean the Price List](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Selective dropna](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · March Orders](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Days to First Purchase](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Rising Sales Days](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Drop Duplicate Emails

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2882 – Drop Duplicate Rows

Write `unique_emails(df)` that removes rows with a duplicate `email`, keeping the **first** occurrence.

**Input** — run this first:

```python
import pandas as pd
users = pd.DataFrame({
    "id":    [1, 2, 3, 4],
    "name":  ["Asha", "Ben", "Asha K", "Chirag"],
    "email": ["asha@x.com", "ben@x.com", "asha@x.com", "chirag@x.com"],
})
```

**Test** — run this after writing your function:

```python
print(unique_emails(users))
```

**Expected output:**

```text
   id    name         email
0   1    Asha    asha@x.com
1   2     Ben     ben@x.com
3   4  Chirag  chirag@x.com
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Fill Missing Quantity

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 2887 – Fill Missing Data

Write `fill_qty(df)` that replaces missing values in the `quantity` column with 0 and makes the column integer.

**Input** — run this first:

```python
import pandas as pd
import numpy as np
stock = pd.DataFrame({"item": ["mug", "pen", "lamp"], "quantity": [12, np.nan, 3]})
```

**Test** — run this after writing your function:

```python
print(fill_qty(stock))
```

**Expected output:**

```text
   item  quantity
0   mug        12
1   pen         0
2  lamp         3
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Clean the Price List

**Level:** 🟠 Medium · **Type:** Situation-based

A supplier sent prices like `'₹1,299'` and names with stray spaces and mixed case.
Write `clean(df)` that:
1. strips spaces and converts `product` to Title Case
2. converts `price` to a number (remove `₹` and `,`)

Return the cleaned DataFrame.

**Input** — run this first:

```python
import pandas as pd
raw = pd.DataFrame({
    "product": ["  desk LAMP", "usb-c hub ", "Coffee mug"],
    "price":   ["₹1,299", "₹1,599", "₹349"],
})
```

**Test** — run this after writing your function:

```python
print(clean(raw))
```

**Expected output:**

```text
      product   price
0   Desk Lamp  1299.0
1   Usb-C Hub  1599.0
2  Coffee Mug   349.0
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Selective dropna

**Level:** 🔴 Hard · **Type:** Tricky

Write `prepare(df)` that:
- drops rows where `amount` is missing (but **keeps** rows where only `coupon` is missing)
- converts `amount` to int

Return `(rows_left, amount_dtype_as_string)`.

**Input** — run this first:

```python
import pandas as pd
import numpy as np
payments = pd.DataFrame({
    "id":     [1, 2, 3, 4, 5],
    "amount": [500, np.nan, 1200, 300, np.nan],
    "coupon": ["NEW10", None, None, "FEST", "FEST"],
})
```

**Test** — run this after writing your function:

```python
print(prepare(payments))
```

**Expected output:**

```text
(3, 'int64')
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Daily_Store_Sales.csv](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · March Orders

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return `order_id` and `order_date` of every order placed in **March 2025**, without using `LIKE` or `SUBSTR`.

**Expected output:**

| order_id | order_date |
|---|---|
| 1006 | 2025-03-05 |
| 1007 | 2025-03-08 |
| 1008 | 2025-03-15 |
| 1009 | 2025-03-22 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Days to First Purchase

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Rising Sales Days

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 197 – Rising Temperature · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

For the **Andheri** store, return the `sale_date` and `revenue` of every day on which revenue was **higher than on the
previous calendar day**. Use a self join on the date (no window functions).

**Expected output:**

| sale_date | revenue |
|---|---|
| 2025-06-02 | 15000 |
| 2025-06-04 | 18000 |
| 2025-06-06 | 21000 |
| 2025-06-08 | 16000 |


---

✅ Done? Check your work in [Answers/Day-18/answers.md](../../Answers/Day-18/answers.md)

