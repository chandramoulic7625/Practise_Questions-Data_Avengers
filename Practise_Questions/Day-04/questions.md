# Day-04 — Lists & NULLs

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Lists, list methods | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | IS NULL, COALESCE, COUNT behaviour with NULL | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Remove Duplicates, Keep Order](#py-1) — Easy · Direct
- 🐍 [PY-2 · Second Largest Order Value](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Push Failed Readings to the End](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Rotate the Week](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Missing Salaries](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Contact Sheet](#sql-2) — Medium · Indirect
- 🗄️ [SQL-3 · Three Ways to Count](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Remove Duplicates, Keep Order

**Level:** 🟢 Easy · **Type:** Direct

Write `dedupe(items)` that removes duplicates from a list but keeps the **first occurrence order**.

**Input** — run this first:

```python
# City of the customer behind each of the first 12 orders (orders + customers tables)
order_cities = ["Mumbai", "Delhi", "Mumbai", "Bengaluru", "Mumbai", "Delhi",
                "Kolkata", "Mumbai", "Chennai", "Mumbai", "Bengaluru", "Delhi"]

# Search terms typed by users (case differs)
search_terms = ["pen", "Pen", "pen"]
```

**Test** — run this after writing your function:

```python
print(dedupe(order_cities))
print(dedupe(search_terms))
```

**Expected output:**

```text
['Mumbai', 'Delhi', 'Bengaluru', 'Kolkata', 'Chennai']
['pen', 'Pen']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Second Largest Order Value

**Level:** 🟢 Easy · **Type:** Data-based

Write `second_largest(values)` that returns the second largest **distinct** value in the list, or `None` if it does not exist.

**Input** — run this first:

```python
# Bill value of orders 1001-1008 (quantity x unit_price, from order_items)
order_values = [2345, 2499, 1997, 1899, 2195, 698, 1294, 2399]

# A day where both orders had the same value
same_values = [300, 300]
```

**Test** — run this after writing your function:

```python
print(second_largest(order_values))
print(second_largest(same_values))
```

**Expected output:**

```text
2399
None
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Push Failed Readings to the End

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** LeetCode 283 – Move Zeroes

A sensor sends `0` when a reading fails. Write `move_zeros(readings)` that returns a **new list** with every
non-zero reading in its original order, followed by all the zeros.

**Input** — run this first:

```python
# Temperature sensor readings (0 = failed reading)
readings = [0, 5, 0, 3, 12]
all_failed = [0, 0]
```

**Test** — run this after writing your function:

```python
print(move_zeros(readings))
print(move_zeros(all_failed))
print(readings)   # the original list must not change
```

**Expected output:**

```text
[5, 3, 12, 0, 0]
[0, 0]
[0, 5, 0, 3, 12]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Rotate the Week

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 189 – Rotate Array

Write `rotate(nums, k)` that returns a new list rotated to the right by `k` steps.
`k` can be larger than the length of the list.

**Input** — run this first:

```python
# Weekly staff rota and two small edge cases
week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
pair = [1, 2]
single = [9]
```

**Test** — run this after writing your function:

```python
print(rotate(week, 3))
print(rotate(pair, 5))
print(rotate(single, 0))
```

**Expected output:**

```text
['Fri', 'Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu']
[2, 1]
[9]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Missing Salaries

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return the `name` of employees whose salary has **not been recorded**.

**Expected output:**

| name |
|---|
| Deepak Jain |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Contact Sheet

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Create a contact sheet with every customer's `name` and an `email_to_use` column.
When the email is missing, the sheet should show the text `not provided` instead.
Order by `customer_id`.

**Expected output:**

| name | email_to_use |
|---|---|
| Aarav Mehta | aarav@gmail.com |
| Diya Sharma | diya.sharma@yahoo.com |
| Kabir Khan | not provided |
| Isha Patel | isha@gmail.com |
| Rohan Das | rohan.das@outlook.com |
| Meera Iyer | meera@gmail.com |
| Arjun Nair | arjun.nair@gmail |
| Sara Ali | sara@yahoo.com |
| Vikram Rao | not provided |
| Neha Gupta | neha.gupta@gmail.com |
| aditya verma | ADITYA@GMAIL.COM |
| Pooja Reddy | pooja@gmail.com |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Three Ways to Count

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

In one query on `employees`, return:
- `total_rows` — number of employees
- `salaries_recorded` — number of employees whose salary is known
- `distinct_salaries` — number of different salary values

Before running it, predict the three numbers. Why are they different?

**Expected output:**

| total_rows | salaries_recorded | distinct_salaries |
|---|---|---|
| 13 | 12 | 11 |


---

✅ Done? Check your work in [Answers/Day-04/answers.md](../../Answers/Day-04/answers.md)

