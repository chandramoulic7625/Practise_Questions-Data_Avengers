# Day-16 — NumPy Operations & Advanced Subqueries

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Vectorised maths, reshape, broadcasting, argmax | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Subqueries in FROM, correlated subqueries, EXISTS / NOT EXISTS | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Vectorised Revenue](#py-1) — Easy · Direct
- 🐍 [PY-2 · Quarterly Totals](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Centre the Columns](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Best Day per Store](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Average Orders per Buyer](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Above-average Spenders](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · The NOT IN Trap](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Vectorised Revenue

**Level:** 🟢 Easy · **Type:** Direct

Write `total_revenue(prices, quantities)` that multiplies the two arrays element-wise and returns the total as an int.
No loops.

**Input** — run this first:

```python
# Input data
prices = [799, 249, 1299]
quantities = [2, 3, 1]
```

**Test** — run this after writing your function:

```python
print(total_revenue(prices, quantities))
```

**Expected output:**

```text
3644
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Quarterly Totals

**Level:** 🟢 Easy · **Type:** Data-based

Twelve monthly sales figures are given in order. Write `quarterly(monthly)` that reshapes them into a 4×3 array
(one row per quarter) and returns the quarterly totals as a list.

**Input** — run this first:

```python
# Input data
monthly = [10, 12, 9, 14, 15, 13, 20, 18, 22, 11, 9, 30]
```

**Test** — run this after writing your function:

```python
print(quarterly(monthly))
```

**Expected output:**

```text
[31, 42, 60, 50]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Centre the Columns

**Level:** 🟠 Medium · **Type:** Indirect

Each row of a matrix is a store and each column is a product. Write `centre(matrix)` that subtracts each
**column's mean** from that column (so every column averages 0) using broadcasting. Round to 2 decimals.

**Input** — run this first:

```python
# Input data
matrix = [[10, 200], [20, 400], [30, 600]]
```

**Test** — run this after writing your function:

```python
print(centre(matrix))
```

**Expected output:**

```text
[[ -10. -200.]
 [   0.    0.]
 [  10.  200.]]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Best Day per Store

**Level:** 🔴 Hard · **Type:** Tricky

`sales` is a 2-D array: one row per store, one column per day. Write `best_days(sales)` that returns, for each store,
the **day number (1-based)** with the highest sales. If there is a tie, the earliest day wins.

**Input** — run this first:

```python
# Input data
sales = [[120, 150, 110, 180], [90, 140, 140, 130]]
```

**Test** — run this after writing your function:

```python
print(best_days(sales))
```

**Expected output:**

```text
[4, 2]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Average Orders per Buyer

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Among customers who placed at least one order, what is the **average number of orders per customer**?
Return it as `avg_orders` (rounded to 2 decimals) using a subquery in `FROM`.

**Expected output:**

| avg_orders |
|---|
| 2.0 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Above-average Spenders

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Marketing wants customers whose total spend (all orders, all statuses) is **above the average total spend per customer**.
Return `customer_id` and `total_spend`, highest first.

**Expected output:**

| customer_id | total_spend |
|---|---|
| 1 | 7988 |
| 2 | 6395 |
| 3 | 5697 |
| 6 | 4387 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · The NOT IN Trap

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

A colleague wrote this to find departments with no employees, and it returns **nothing**:

```sql
SELECT department_name FROM departments
WHERE department_id NOT IN (SELECT department_id FROM employees);
```

Explain why, and write a version that correctly returns the empty department(s) using `NOT EXISTS`.

**Expected output:**

| department_name |
|---|
| Finance |


---

✅ Done? Check your work in [Answers/Day-16/answers.md](../../Answers/Day-16/answers.md)

