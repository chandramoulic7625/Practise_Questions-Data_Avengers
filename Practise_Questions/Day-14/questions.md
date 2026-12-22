# Day-14 — Week 2 Revision

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Mixed: functions, comprehensions, errors, algorithms | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Mixed: joins, CASE, string functions | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · All Positive?](#py-1) — Easy · Direct
- 🐍 [PY-2 · Price Lookup](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Majority Vote](#py-3) — Medium · Data-based
- 🐍 [PY-4 · Merge Meeting Slots](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Recent Hires](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Average Order Value by Channel](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Multi-category Buyers](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · All Positive?

**Level:** 🟢 Easy · **Type:** Direct

Write `all_positive(values)` that returns `True` only if every value is greater than 0. Use the built-in `all()`.

**Input** — run this first:

```python
# Input data
values_1 = [3, 8, 1]
values_2 = [3, 0, 1]
values_3 = []
```

**Test** — run this after writing your function:

```python
print(all_positive(values_1))
print(all_positive(values_2))
print(all_positive(values_3))
```

**Expected output:**

```text
True
False
True
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Price Lookup

**Level:** 🟢 Easy · **Type:** Data-based

Write `price_lookup(products, prices)` that pairs two equal-length lists into a `{product: price}` dictionary.

**Input** — run this first:

```python
# Input data
products = ['mouse', 'hub', 'lamp']
prices = [799, 1599, 1299]
```

**Test** — run this after writing your function:

```python
print(price_lookup(products, prices))
```

**Expected output:**

```text
{'mouse': 799, 'hub': 1599, 'lamp': 1299}
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Majority Vote

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 169 – Majority Element

In a poll, one option received **more than half** of all votes. Write `majority(votes)` that returns it.
Bonus: solve it in O(1) extra space.

**Input** — run this first:

```python
# Input data
votes_1 = ['app', 'web', 'app', 'app', 'store']
votes_2 = [2, 2, 1, 1, 1, 2, 2]
```

**Test** — run this after writing your function:

```python
print(majority(votes_1))
print(majority(votes_2))
```

**Expected output:**

```text
app
2
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Merge Meeting Slots

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 56 – Merge Intervals

Meeting slots are `[start, end]` pairs (not sorted). Write `merge_slots(slots)` that merges overlapping slots
(touching slots like `[1,4]` and `[4,5]` also merge) and returns them sorted.

**Input** — run this first:

```python
# Input data
slots_1 = [[8, 10], [1, 3], [2, 6], [15, 18]]
slots_2 = [[1, 4], [4, 5]]
```

**Test** — run this after writing your function:

```python
print(merge_slots(slots_1))
print(merge_slots(slots_2))
```

**Expected output:**

```text
[[1, 6], [8, 10], [15, 18]]
[[1, 5]]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Recent Hires

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return `name`, `department_name` and `hire_date` of employees hired **on or after 2022-01-01**, ordered by `hire_date`.

**Expected output:**

| name | department_name | hire_date |
|---|---|---|
| Sneha Kulkarni | Analytics | 2022-01-10 |
| Nikita Bose | Marketing | 2022-08-16 |
| Lakshmi Rao | Engineering | 2023-02-01 |
| Ritu Singh | Sales | 2023-05-05 |
| Deepak Jain | Sales | 2024-03-11 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Average Order Value by Channel

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Is the app or the website bringing bigger baskets? For **delivered** orders only, return `channel`, `orders`
and `avg_order_value` (average order total, rounded to 2 decimals).

**Expected output:**

| channel | orders | avg_order_value |
|---|---|---|
| app | 10 | 2175.2 |
| web | 5 | 2438.2 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Multi-category Buyers

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`products`](../../datasets/csv/AvengerMart_Products.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Return the `name` of customers who have bought products from **at least 2 different categories**
(any order status), with the number of categories as `categories`. Order by `categories` descending, then name.

**Expected output:**

| name | categories |
|---|---|
| Aarav Mehta | 3 |
| Isha Patel | 3 |
| Neha Gupta | 3 |
| Rohan Das | 3 |
| Diya Sharma | 2 |
| Kabir Khan | 2 |
| Meera Iyer | 2 |


---

✅ Done? Check your work in [Answers/Day-14/answers.md](../../Answers/Day-14/answers.md)

