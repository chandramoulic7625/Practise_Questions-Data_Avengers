# Day-08 — Functions & INNER JOIN

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Functions, default arguments, *args | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | INNER JOIN (2 and 3 tables) | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Final Price with Defaults](#py-1) — Easy · Direct
- 🐍 [PY-2 · Average Rating, Any Number of Inputs](#py-2) — Medium · Indirect
- 🐍 [PY-3 · The Shared Shopping Cart Bug](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · June Orders with Names](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Employees with Department](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Revenue by Category](#sql-3) — Medium · Situation-based
- 🗄️ [SQL-4 · Top Spender](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Final Price with Defaults

**Level:** 🟢 Easy · **Type:** Direct

Write `final_price(price, discount=0, tax=0.18)` that applies the discount percentage first and then the tax rate.
Return the result rounded to 2 decimals.

**Input** — run this first:

```python
# No separate input data — the Test cell passes the values directly.
```

**Test** — run this after writing your function:

```python
print(final_price(1000))
print(final_price(1000, 10))
print(final_price(1000, discount=10, tax=0.05))
```

**Expected output:**

```text
1180.0
1062.0
945.0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Average Rating, Any Number of Inputs

**Level:** 🟠 Medium · **Type:** Indirect

Ratings arrive one by one, and the number of ratings is not fixed. Write `average_rating(*ratings)` that returns the
average rounded to 1 decimal, or `0` when no rating was passed.

**Input** — run this first:

```python
# No separate input data — the Test cell passes the values directly.
```

**Test** — run this after writing your function:

```python
print(average_rating(4, 5, 3))
print(average_rating(5))
print(average_rating())
```

**Expected output:**

```text
4.0
5.0
0
```

---

<a id="py-3"></a>

## 🐍 PY-3 · The Shared Shopping Cart Bug

**Level:** 🔴 Hard · **Type:** Tricky

A teammate wrote this function. Calling it twice for two **different** customers returns `['pen', 'book']` the second time.

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart
```

Explain the bug and write a fixed `add_item(item, cart=None)` so that each call without a cart starts a new cart.

**Input** — run this first:

```python
# Input data
item_1 = 'pen'
item_2 = 'book'
item_3 = 'mug'
cart = ['lamp']
```

**Test** — run this after writing your function:

```python
print(add_item(item_1))
print(add_item(item_2))
print(add_item(item_3, cart))
```

**Expected output:**

```text
['pen']
['book']
['lamp', 'mug']
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · June Orders with Names

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return `order_id`, the customer's `name` and `order_date` for every order placed in **June 2025**, ordered by `order_id`.

**Expected output:**

| order_id | name | order_date |
|---|---|---|
| 1017 | Vikram Rao | 2025-06-03 |
| 1018 | Neha Gupta | 2025-06-10 |
| 1019 | Meera Iyer | 2025-06-18 |
| 1020 | Kabir Khan | 2025-06-25 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Employees with Department

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return each employee's `name` with their `department_name`, ordered by `emp_id`.
Only employees who belong to a department should appear.

**Expected output:**

| name | department_name |
|---|---|
| Anita Desai | Analytics |
| Rahul Verma | Analytics |
| Sneha Kulkarni | Analytics |
| Karan Malhotra | Engineering |
| Priya Menon | Engineering |
| Farhan Sheikh | Engineering |
| Lakshmi Rao | Engineering |
| Tarun Joshi | Marketing |
| Nikita Bose | Marketing |
| Manish Yadav | Sales |
| Ritu Singh | Sales |
| Deepak Jain | Sales |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Revenue by Category

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

The category managers want to know how much each category has sold across **all** order lines.
Return `category` and `revenue` (`quantity × unit_price`), highest revenue first.

**Expected output:**

| category | revenue |
|---|---|
| Electronics | 25834 |
| Home | 10334 |
| Stationery | 5868 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Top Spender

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Find the customer who spent the most on **delivered** orders.
Return `name` and `total_spent` (sum of `quantity × unit_price`).

**Expected output:**

| name | total_spent |
|---|---|
| Aarav Mehta | 7988 |


---

✅ Done? Check your work in [Answers/Day-08/answers.md](../../Answers/Day-08/answers.md)

