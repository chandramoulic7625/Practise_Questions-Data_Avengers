# Day-09 — Comprehensions & LEFT JOIN

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | List/dict comprehensions, lambda, sorted with key | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | LEFT JOIN, anti-join (IS NULL) | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Squares of Even Numbers](#py-1) — Easy · Direct
- 🐍 [PY-2 · Sort Staff by Salary](#py-2) — Easy · Data-based
- 🐍 [PY-3 · High-value Successful Transactions](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Transpose a Data Table](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Customers Who Never Ordered](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Dead Stock](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Order Count for Every Customer](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Squares of Even Numbers

**Level:** 🟢 Easy · **Type:** Direct

Using a **list comprehension**, write `even_squares(nums)` that returns the squares of the even numbers only.

**Input** — run this first:

```python
# Input data
nums_1 = [1, 2, 3, 4, 5, 6]
nums_2 = [7, 9]
```

**Test** — run this after writing your function:

```python
print(even_squares(nums_1))
print(even_squares(nums_2))
```

**Expected output:**

```text
[4, 16, 36]
[]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Sort Staff by Salary

**Level:** 🟢 Easy · **Type:** Data-based

Given a list of `(name, salary)` tuples, write `by_salary(staff)` that returns the names sorted by salary, highest first.
Use `sorted` with a `lambda` key.

**Input** — run this first:

```python
# Input data
staff = [('Asha', 52000), ('Ben', 75000), ('Chirag', 61000)]
```

**Test** — run this after writing your function:

```python
print(by_salary(staff))
```

**Expected output:**

```text
['Ben', 'Chirag', 'Asha']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · High-value Successful Transactions

**Level:** 🟠 Medium · **Type:** Situation-based

Payments arrive as dictionaries. Write `flagged_ids(txns)` that returns the `id`s of transactions with
`amount > 1000` **and** `status == 'success'`, using a single comprehension.

**Input** — run this first:

```python
# Input data
txns = [
    {'id': 1, 'amount': 1500, 'status': 'success'},
    {'id': 2, 'amount': 900, 'status': 'success'},
    {'id': 3, 'amount': 2500, 'status': 'failed'},
    {'id': 4, 'amount': 1001, 'status': 'success'},
]
```

**Test** — run this after writing your function:

```python
print(flagged_ids(txns))
```

**Expected output:**

```text
[1, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Transpose a Data Table

**Level:** 🔴 Hard · **Type:** Tricky

A table is stored as a list of rows. Write `transpose(rows)` that returns the list of columns.
Solve it in one line (hint: `zip` and unpacking).

**Input** — run this first:

```python
# Input data
rows_1 = [[1, 2, 3], [4, 5, 6]]
rows_2 = [['id', 'name'], [1, 'Asha'], [2, 'Ben']]
```

**Test** — run this after writing your function:

```python
print(transpose(rows_1))
print(transpose(rows_2))
```

**Expected output:**

```text
[[1, 4], [2, 5], [3, 6]]
[['id', 1, 2], ['name', 'Asha', 'Ben']]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Customers Who Never Ordered

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 183 – Customers Who Never Order · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return the `name` of every customer who has **never placed an order**.

**Expected output:**

| name |
|---|
| aditya verma |
| Pooja Reddy |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Dead Stock

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

The warehouse wants to clear products that have **never appeared in any order**.
Return their `product_id` and `product_name`.

**Expected output:**

| product_id | product_name |
|---|---|
| 108 | Water Bottle |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Order Count for Every Customer

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return **every** customer's `name` with their number of orders as `order_count` — customers with no orders must show `0`.
Order by `customer_id`.

**Expected output:**

| name | order_count |
|---|---|
| Aarav Mehta | 4 |
| Diya Sharma | 3 |
| Kabir Khan | 2 |
| Isha Patel | 2 |
| Rohan Das | 2 |
| Meera Iyer | 2 |
| Arjun Nair | 1 |
| Sara Ali | 1 |
| Vikram Rao | 1 |
| Neha Gupta | 2 |
| aditya verma | 0 |
| Pooja Reddy | 0 |


---

✅ Done? Check your work in [Answers/Day-09/answers.md](../../Answers/Day-09/answers.md)

