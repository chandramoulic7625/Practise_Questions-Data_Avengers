# Day-05 — Tuples, Sets & Aggregates

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Tuples, sets, set operations | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | COUNT, SUM, AVG, MIN, MAX | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Customers in Both Campaigns](#py-1) — Easy · Direct
- 🐍 [PY-2 · Coupon Used Twice?](#py-2) — Medium · Indirect
- 🐍 [PY-3 · Top Products from Raw Sales](#py-3) — Hard · Data-based
- 🗄️ [SQL-1 · Order Counts](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Price Summary](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Line-item Revenue](#sql-3) — Medium · Situation-based
- 🗄️ [SQL-4 · Two Averages of Salary](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Customers in Both Campaigns

**Level:** 🟢 Easy · **Type:** Direct

Write `common_customers(campaign_a, campaign_b)` that returns a **sorted list** of customer IDs present in both lists.

**Input** — run this first:

```python
# customer_ids reached by two email campaigns
diwali_campaign = [5, 1, 9, 3]
newyear_campaign = [3, 7, 9, 9]

# Two small campaigns with no overlap
test_a, test_b = [1], [2]
```

**Test** — run this after writing your function:

```python
print(common_customers(diwali_campaign, newyear_campaign))
print(common_customers(test_a, test_b))
```

**Expected output:**

```text
[3, 9]
[]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Coupon Used Twice?

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 217 – Contains Duplicate

Each time a coupon is redeemed, the customer ID is logged. Write `has_repeat(customer_ids)` that returns
`True` if any customer redeemed more than once, otherwise `False`. Try to solve it in one line.

**Input** — run this first:

```python
# customer_id behind each order 1001-1020 (orders table)
coupon_log = [1, 2, 1, 3, 4, 2, 5, 1, 6, 4, 7, 8, 2, 10, 5, 1, 9, 10, 6, 3]

# Coupon log for a brand-new store
new_store_log = [11, 12, 3]
```

**Test** — run this after writing your function:

```python
print(has_repeat(coupon_log))
print(has_repeat(new_store_log))
```

**Expected output:**

```text
True
False
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Top Products from Raw Sales

**Level:** 🔴 Hard · **Type:** Data-based

Sales are logged as `(product, quantity)` tuples and the same product can appear many times.
Write `top_products(sales, k)` that returns the top `k` products as a list of `(product, total_quantity)` tuples,
sorted by total quantity (highest first); break ties alphabetically by product name.

**Input** — run this first:

```python
# (product_name, quantity) for every line of orders 1001-1008 (order_items + products tables)
sales = [
    ("Wireless Mouse", 2), ("Notebook Pack", 3), ("Mechanical Keyboard", 1),
    ("Desk Lamp", 1), ("Coffee Mug", 2), ("Laptop Stand", 1),
    ("USB-C Hub", 1), ("Gel Pen Set", 4), ("Coffee Mug", 2),
    ("Wireless Mouse", 1), ("Sticky Notes", 5), ("Mechanical Keyboard", 1),
]
```

**Test** — run this after writing your function:

```python
for product, total in top_products(sales, 3):
    print(product, total)
```

**Expected output:**

```text
Sticky Notes 5
Coffee Mug 4
Gel Pen Set 4
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Order Counts

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return the total number of orders as `total_orders` and the number of different customers who ordered as `unique_customers`.

**Expected output:**

| total_orders | unique_customers |
|---|---|
| 20 | 10 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Price Summary

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return the `min_price`, `max_price` and `avg_price` (rounded to 2 decimals) of all products.

**Expected output:**

| min_price | max_price | avg_price |
|---|---|---|
| 99 | 2499 | 944.0 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Line-item Revenue

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Finance wants two numbers from `order_items`:
- `total_revenue` — the sum of `quantity × unit_price` over all lines
- `avg_line_value` — the average of `quantity × unit_price` per line, rounded to 2 decimals

**Expected output:**

| total_revenue | avg_line_value |
|---|---|
| 42036 | 1401.2 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Two Averages of Salary

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return two averages of employee salary, both rounded to 2 decimals:
- `avg_ignoring_nulls` — the normal average
- `avg_null_as_zero` — the average if a missing salary were treated as 0

Explain why they differ.

**Expected output:**

| avg_ignoring_nulls | avg_null_as_zero |
|---|---|
| 110666.67 | 102153.85 |


---

✅ Done? Check your work in [Answers/Day-05/answers.md](../../Answers/Day-05/answers.md)

