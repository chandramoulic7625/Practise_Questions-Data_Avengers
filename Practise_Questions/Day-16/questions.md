# Day-16 — NumPy Operations & Advanced Subqueries

**Python topic:** Vectorised maths, reshape, broadcasting, argmax  
**SQL topic:** Subqueries in FROM, correlated subqueries, EXISTS / NOT EXISTS  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Vectorised Revenue | Easy | Python | Direct |
| Q2 | Average Orders per Buyer | Easy | SQL | Direct |
| Q3 | Quarterly Totals | Easy | Python | Data-based |
| Q4 | Above-average Spenders | Medium | SQL | Situation-based |
| Q5 | Centre the Columns | Medium | Python | Indirect |
| Q6 | The NOT IN Trap | Hard | SQL | Tricky |
| Q7 | Best Day per Store | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Vectorised Revenue

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `total_revenue(prices, quantities)` that multiplies the two arrays element-wise and returns the total as an int.
No loops.

**Examples:**

```python
>>> total_revenue([799, 249, 1299], [2, 3, 1])
3644
```

---

### Q2. Average Orders per Buyer

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Among customers who placed at least one order, what is the **average number of orders per customer**?
Return it as `avg_orders` (rounded to 2 decimals) using a subquery in `FROM`.

**Expected output:**

| avg_orders |
|---|
| 2.0 |

---

### Q3. Quarterly Totals

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Twelve monthly sales figures are given in order. Write `quarterly(monthly)` that reshapes them into a 4×3 array
(one row per quarter) and returns the quarterly totals as a list.

**Examples:**

```python
>>> quarterly([10, 12, 9, 14, 15, 13, 20, 18, 22, 11, 9, 30])
[31, 42, 60, 50]
```

---

### Q4. Above-average Spenders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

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

### Q5. Centre the Columns

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

Each row of a matrix is a store and each column is a product. Write `centre(matrix)` that subtracts each
**column's mean** from that column (so every column averages 0) using broadcasting. Round to 2 decimals.

**Examples:**

```python
>>> centre([[10, 200], [20, 400], [30, 600]])
array([[ -10., -200.],
       [   0.,    0.],
       [  10.,  200.]])
```

---

### Q6. The NOT IN Trap

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

### Q7. Best Day per Store

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

`sales` is a 2-D array: one row per store, one column per day. Write `best_days(sales)` that returns, for each store,
the **day number (1-based)** with the highest sales. If there is a tie, the earliest day wins.

**Examples:**

```python
>>> best_days([[120, 150, 110, 180], [90, 140, 140, 130]])
[4, 2]
```

