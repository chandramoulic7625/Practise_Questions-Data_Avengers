# Day-20 — Merging & LAG / LEAD

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | concat, merge (inner / left / indicator) | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | LAG, LEAD, day-over-day change | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Stack Two Months](#py-1) — Easy · Direct
- 🐍 [PY-2 · Attach Customer Names](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Orphan Orders](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · The Exploding Merge](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Previous Day Revenue](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Koramangala Daily Change](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Gap Between Orders](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Stack Two Months

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 2888 – Reshape Data: Concatenate

Write `stack(jan, feb)` that stacks the two DataFrames vertically with a fresh 0..n-1 index.

**Input** — run this first:

```python
import pandas as pd
jan = pd.DataFrame({"month": ["Jan", "Jan"], "store": ["A", "B"], "revenue": [120, 90]})
feb = pd.DataFrame({"month": ["Feb", "Feb"], "store": ["A", "B"], "revenue": [135, 80]})
```

**Test** — run this after writing your function:

```python
print(stack(jan, feb))
```

**Expected output:**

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

Write `with_names(orders, customers)` that adds each customer's `name` to the orders (inner merge on `customer_id`),
keeping the orders' row order.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3], "customer_id": [10, 20, 10], "amount": [500, 300, 700]})
customers = pd.DataFrame({"customer_id": [10, 20], "name": ["Asha", "Ben"]})
```

**Test** — run this after writing your function:

```python
print(with_names(orders, customers))
```

**Expected output:**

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

Some orders reference customers that are missing from the customer master. Write `orphans(orders, customers)`
that returns the `order_id`s of those orders, using a left merge with `indicator=True`.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "customer_id": [10, 99, 20, 77]})
customers = pd.DataFrame({"customer_id": [10, 20, 30], "name": ["Asha", "Ben", "Chirag"]})
```

**Test** — run this after writing your function:

```python
print(orphans(orders, customers))
```

**Expected output:**

```text
[2, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · The Exploding Merge

**Level:** 🔴 Hard · **Type:** Tricky

Merging `orders` with `promotions` on `product` unexpectedly multiplies the rows, because a product appears more than
once on **both** sides. Write `explode_check(orders, promotions)` that returns
`(rows_after_naive_merge, rows_after_fix)` where the fix keeps only the **latest** promotion per product before merging.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "product": ["mug", "mug", "pen", "lamp"]})
promotions = pd.DataFrame({
    "product": ["mug", "mug", "pen", "pen", "pen"],
    "start":   ["2025-01-01", "2025-03-01", "2025-01-15", "2025-02-01", "2025-04-01"],
    "discount": [5, 10, 5, 8, 12],
})
```

**Test** — run this after writing your function:

```python
print(explode_check(orders, promotions))
```

**Expected output:**

```text
(7, 3)
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Daily_Store_Sales.csv](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Previous Day Revenue

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`daily_sales`](../../datasets/csv/AvengerMart_Daily_Store_Sales.csv)

For the **Andheri** store, return `sale_date`, `revenue` and the previous day's revenue as `prev_revenue` using `LAG()`.

**Expected output:**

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

The Koramangala manager wants to see how revenue moved each day. Return `sale_date`, `revenue` and `change`
(today's revenue minus the previous day's). The first day should show NULL.

**Expected output:**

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

For customers with more than one order, return `customer_id`, `order_date` and `days_since_prev` — the number of days since
that customer's previous order. Exclude each customer's first order. Order by `customer_id`, `order_date`.

**Expected output:**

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


---

✅ Done? Check your work in [Answers/Day-20/answers.md](../../Answers/Day-20/answers.md)

