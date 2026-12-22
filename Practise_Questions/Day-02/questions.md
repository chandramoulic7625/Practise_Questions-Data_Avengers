# Day-02 — Loops & Sorting

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | for / while loops, range | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | ORDER BY, LIMIT, DISTINCT | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Fizz Buzz Sale Tags](#py-1) — Easy · Direct
- 🐍 [PY-2 · Running Revenue](#py-2) — Medium · Data-based
- 🐍 [PY-3 · Longest Step Streak](#py-3) — Hard · Situation-based
- 🗄️ [SQL-1 · Unique Customer Cities](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Top 3 Expensive Products](#sql-2) — Easy · Direct
- 🗄️ [SQL-3 · Latest App Orders](#sql-3) — Medium · Indirect
- 🗄️ [SQL-4 · Second Highest Salary](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Fizz Buzz Sale Tags

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 412 – Fizz Buzz

For every number from 1 to `n`, create a tag:
- `"FizzBuzz"` if divisible by both 3 and 5
- `"Fizz"` if divisible by 3 only
- `"Buzz"` if divisible by 5 only
- otherwise the number itself as a string

Write `fizz_buzz(n)` that returns the list of tags.

**Input** — run this first:

```python
# Number of shelf slots to tag
n = 15
```

**Test** — run this after writing your function:

```python
print(fizz_buzz(n))
```

**Expected output:**

```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Running Revenue

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 1480 – Running Sum of 1d Array

Given a list of daily revenues, return a list where each element is the total revenue **up to and including** that day.

**Input** — run this first:

```python
# Andheri store revenue, 2025-06-01 to 2025-06-08 (from the daily_sales table)
andheri_revenue = [12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000]

# A store that opened yesterday
new_store_revenue = [5000]
```

**Test** — run this after writing your function:

```python
print(running_sum(andheri_revenue))
print(running_sum(new_store_revenue))
```

**Expected output:**

```text
[12000, 27000, 38000, 56000, 73500, 94500, 103500, 119500]
[5000]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Longest Step Streak

**Level:** 🔴 Hard · **Type:** Situation-based · **Practice link:** Similar to LeetCode 485 – Max Consecutive Ones

A fitness app stores daily step counts. Write `longest_streak(steps, goal)` that returns the length of the
**longest run of consecutive days** on which the step count was at least `goal`.

**Input** — run this first:

```python
# Daily step counts for two users over the same days
riya_steps = [8000, 12000, 10500, 4000, 11000, 10000, 10001, 9999]
sam_steps = [500, 600]
goal = 10000
```

**Test** — run this after writing your function:

```python
print("Riya:", longest_streak(riya_steps, goal))
print("Sam:", longest_streak(sam_steps, goal))
```

**Expected output:**

```text
Riya: 3
Sam: 0
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Unique Customer Cities

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return every distinct `city` from the `customers` table in alphabetical order.

**Expected output:**

| city |
|---|
|  Pune |
| Bengaluru |
| Chennai |
| Delhi |
| Hyderabad |
| Kolkata |
| Mumbai |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Top 3 Expensive Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return the `product_name` and `price` of the 3 most expensive products, highest price first.

**Expected output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Latest App Orders

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

The app team wants to look at the **five most recent** orders that came through their channel.
Return `order_id`, `order_date` and `status`, newest first.

**Expected output:**

| order_id | order_date | status |
|---|---|---|
| 1020 | 2025-06-25 | delivered |
| 1018 | 2025-06-10 | delivered |
| 1016 | 2025-05-28 | delivered |
| 1015 | 2025-05-15 | cancelled |
| 1013 | 2025-04-20 | delivered |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Second Highest Salary

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 176 – Second Highest Salary · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return the **second highest distinct salary** from `employees` as `second_highest_salary`.

Watch out: two employees may share the same salary, and some salaries are missing.

**Expected output:**

| second_highest_salary |
|---|
| 160000 |


---

✅ Done? Check your work in [Answers/Day-02/answers.md](../../Answers/Day-02/answers.md)

