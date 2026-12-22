# Day-21 — Week 3 Revision

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Mixed: NumPy, pandas cleaning / groupby / merge | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Mixed: subqueries, CTEs, windows | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Sort by Two Columns](#py-1) — Easy · Direct
- 🐍 [PY-2 · Share Above Target](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Fill with Group Average](#py-3) — Medium · Data-based
- 🐍 [PY-4 · Best Seller in Each Category](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Most Expensive per Category](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Top 2 Earners per Department](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Three Days in a Row](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Sort by Two Columns

**Level:** 🟢 Easy · **Type:** Direct

Write `sort_staff(df)` that sorts by `dept` A→Z and, within a department, by `salary` high→low.

**Input** — run this first:

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya"],
    "dept":   ["Sales", "Data", "Sales", "Data"],
    "salary": [60000, 90000, 75000, 85000],
})
```

**Test** — run this after writing your function:

```python
print(sort_staff(staff))
```

**Expected output:**

```text
     name   dept  salary
1     Ben   Data   90000
3    Diya   Data   85000
2  Chirag  Sales   75000
0    Asha  Sales   60000
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Share Above Target

**Level:** 🟢 Easy · **Type:** Data-based

Write `pct_above(values, target)` that returns the percentage of values that are **at least** `target`,
rounded to 1 decimal, using NumPy (hint: the mean of a boolean array).

**Input** — run this first:

```python
# Input data
values = [12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000]
```

**Test** — run this after writing your function:

```python
print(pct_above(values, 15000))
```

**Expected output:**

```text
62.5
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Fill with Group Average

**Level:** 🟠 Medium · **Type:** Data-based

Write `fill_group_mean(df)` that fills missing `rating` values with the **average rating of the same category**
(rounded to 1 decimal).

**Input** — run this first:

```python
import pandas as pd
import numpy as np
reviews = pd.DataFrame({
    "product":  ["Mouse", "Hub", "Keyboard", "Mug", "Lamp", "Bottle"],
    "category": ["Electronics", "Electronics", "Electronics", "Home", "Home", "Home"],
    "rating":   [4.5, np.nan, 4.0, 3.5, np.nan, 4.2],
})
```

**Test** — run this after writing your function:

```python
print(fill_group_mean(reviews))
```

**Expected output:**

```text
    product     category  rating
0     Mouse  Electronics     4.5
1       Hub  Electronics     4.2
2  Keyboard  Electronics     4.0
3       Mug         Home     3.5
4      Lamp         Home     3.8
5    Bottle         Home     4.2
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Best Seller in Each Category

**Level:** 🔴 Hard · **Type:** Tricky

Write `best_sellers(df)` that returns, for each category, the product with the highest revenue (`price × units`)
and that revenue. Return a DataFrame with columns `category`, `product`, `revenue`, sorted by category.

**Input** — run this first:

```python
import pandas as pd
sales = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
    "units":    [6, 4, 3, 15, 9, 4, 12],
})
```

**Test** — run this after writing your function:

```python
print(best_sellers(sales))
```

**Expected output:**

```text
      category   product  revenue
0  Electronics  Keyboard     9996
1         Home      Lamp     5196
2   Stationery  Notebook     3735
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv) · [AvengerMart_User_Logins.csv](../../datasets/csv/AvengerMart_User_Logins.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Most Expensive per Category

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return each `category` with its highest product price as `max_price`, ordered by category.

**Expected output:**

| category | max_price |
|---|---|
| Electronics | 2499 |
| Home | 1299 |
| Stationery | 249 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Top 2 Earners per Department

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** Similar to LeetCode 185 – Department Top Three Salaries · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return `department_name`, `name` and `salary` of the **top 2 distinct salaries in each department**
(if two people share a salary, both appear). Order by department, then salary descending.

**Expected output:**

| department_name | name | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Analytics | Rahul Verma | 95000 |
| Engineering | Farhan Sheikh | 165000 |
| Engineering | Karan Malhotra | 160000 |
| Marketing | Tarun Joshi | 110000 |
| Marketing | Nikita Bose | 72000 |
| Sales | Manish Yadav | 105000 |
| Sales | Ritu Singh | 65000 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Three Days in a Row

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 180 – Consecutive Numbers · **Table(s):** [`user_logins`](../../datasets/csv/AvengerMart_User_Logins.csv)

Return the `user_id` of users who logged in on **at least 3 consecutive calendar days**.
Note that a user may have duplicate login rows on the same day.

**Expected output:**

| user_id |
|---|
| 1 |
| 3 |


---

✅ Done? Check your work in [Answers/Day-21/answers.md](../../Answers/Day-21/answers.md)

