# Day-15 — NumPy Arrays & Subqueries

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | NumPy arrays, indexing, boolean masks | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Subqueries in WHERE (scalar, IN) | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Array Shape and Mean](#py-1) — Easy · Direct
- 🐍 [PY-2 · Students Above 75](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Min–Max Scaling](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Copy, Not View](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Above-average Products](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Customers with a Cancellation](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Top Earner per Department](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Array Shape and Mean

**Level:** 🟢 Easy · **Type:** Direct

Write `summary(temps)` that converts a list of temperatures to a NumPy array and returns a tuple
`(shape, mean)` with the mean rounded to 2 decimals (as a Python float).

**Input** — run this first:

```python
# Input data
temps = [31.5, 33.0, 29.8, 35.2]
```

**Test** — run this after writing your function:

```python
print(summary(temps))
```

**Expected output:**

```text
((4,), 32.38)
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Students Above 75

**Level:** 🟢 Easy · **Type:** Data-based

Write `above(scores, cutoff)` that returns a NumPy array of the scores strictly greater than `cutoff`, using a boolean mask.

**Input** — run this first:

```python
# Input data
scores = [88, 72, 95, 60, 76]
```

**Test** — run this after writing your function:

```python
print(above(scores, 75))
```

**Expected output:**

```text
[88 95 76]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Min–Max Scaling

**Level:** 🟠 Medium · **Type:** Situation-based

Before feeding prices to a model, they must be scaled to the 0–1 range: `(x − min) / (max − min)`.
Write `min_max_scale(values)` that returns the scaled NumPy array rounded to 2 decimals. Do not use a loop.

**Input** — run this first:

```python
# Input data
values = [799, 2499, 1599, 249, 149]
```

**Test** — run this after writing your function:

```python
print(min_max_scale(values))
```

**Expected output:**

```text
[0.28 1.   0.62 0.04 0.  ]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Copy, Not View

**Level:** 🔴 Hard · **Type:** Tricky

Write `clip_negatives(arr)` that returns a **new** array where negative values are replaced by 0 —
**without changing the original array**. Return `(new_array, original_array)` to prove the original is untouched.

Hint: slicing a NumPy array gives a *view*, not a copy.

**Input** — run this first:

```python
import numpy as np

# Input data
arr = np.array([5, -2, 7, -9, 0])
```

**Test** — run this after writing your function:

```python
print(clip_negatives(arr))
```

**Expected output:**

```text
(array([5, 0, 7, 0, 0]), array([ 5, -2,  7, -9,  0]))
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Above-average Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return `product_name` and `price` of products priced **above the average product price**, highest first.

**Expected output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |
| Desk Lamp | 1299 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customers with a Cancellation

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return the `name` of customers who have **at least one cancelled order**. Use a subquery with `IN` (no JOIN).

**Expected output:**

| name |
|---|
| Kabir Khan |
| Rohan Das |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Top Earner per Department

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 184 – Department Highest Salary · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return `department_name`, `name` and `salary` of the **highest-paid employee in each department**, ordered by department.
Use a subquery (no window functions).

**Expected output:**

| department_name | name | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Engineering | Farhan Sheikh | 165000 |
| Marketing | Tarun Joshi | 110000 |
| Sales | Manish Yadav | 105000 |


---

✅ Done? Check your work in [Answers/Day-15/answers.md](../../Answers/Day-15/answers.md)

