# Day-29 — Mock Interview Day

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Classic interview problems (arrays, hashing, strings) | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Classic interview SQL (Nth highest, top-N, rates) | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Missing Invoice Number](#py-1) — Easy · Direct
- 🐍 [PY-2 · First Unique Character](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Top k Frequent Products](#py-3) — Medium · Data-based
- 🐍 [PY-4 · Product of Everything Else](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Third Highest Salary](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Top 3 Salaries per Department](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · First Orders Delivered](#sql-3) — Hard · Situation-based

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Missing Invoice Number

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 268 – Missing Number

Invoice numbers `0..n` were issued, but one is missing from the list of `n` numbers. Write `missing_number(nums)`
that finds it in O(n) time and O(1) extra space.

**Input** — run this first:

```python
# Input data
nums_1 = [3, 0, 1]
nums_2 = [9, 6, 4, 2, 3, 5, 7, 0, 1]
```

**Test** — run this after writing your function:

```python
print(missing_number(nums_1))
print(missing_number(nums_2))
```

**Expected output:**

```text
2
8
```

---

<a id="py-2"></a>

## 🐍 PY-2 · First Unique Character

**Level:** 🟢 Easy · **Type:** Data-based · **Practice link:** LeetCode 387 – First Unique Character in a String

Write `first_unique(s)` that returns the index of the first character that appears exactly once, or −1.

**Input** — run this first:

```python
# Input data
s_1 = 'leetcode'
s_2 = 'loveleetcode'
s_3 = 'aabb'
```

**Test** — run this after writing your function:

```python
print(first_unique(s_1))
print(first_unique(s_2))
print(first_unique(s_3))
```

**Expected output:**

```text
0
2
-1
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Top k Frequent Products

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 347 – Top K Frequent Elements

Write `top_k(items, k)` that returns the `k` most frequent items, most frequent first (ties broken alphabetically).

**Input** — run this first:

```python
# Input data
items = ['mug', 'pen', 'mug', 'lamp', 'pen', 'mug', 'hub', 'hub']
```

**Test** — run this after writing your function:

```python
print(top_k(items, 2))
```

**Expected output:**

```text
['mug', 'hub']
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Product of Everything Else

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 238 – Product of Array Except Self

Write `except_self(nums)` that returns a list where each element is the product of all **other** elements.
Do it in O(n) **without division** (the list may contain zeros).

**Input** — run this first:

```python
# Input data
nums_1 = [1, 2, 3, 4]
nums_2 = [-1, 1, 0, -3, 3]
```

**Test** — run this after writing your function:

```python
print(except_self(nums_1))
print(except_self(nums_2))
```

**Expected output:**

```text
[24, 12, 8, 6]
[0, 0, 9, 0, 0]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Third Highest Salary

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 177 – Nth Highest Salary · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return the **third highest distinct salary** as `third_highest_salary`. Use `DENSE_RANK()`.

**Expected output:**

| third_highest_salary |
|---|
| 150000 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Top 3 Salaries per Department

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** LeetCode 185 – Department Top Three Salaries · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return `department`, `employee` and `salary` for employees whose salary is among the **top three distinct salaries**
of their department. Order by department, then salary descending, then employee.

**Expected output:**

| department | employee | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Analytics | Rahul Verma | 95000 |
| Analytics | Sneha Kulkarni | 88000 |
| Engineering | Farhan Sheikh | 165000 |
| Engineering | Karan Malhotra | 160000 |
| Engineering | Lakshmi Rao | 120000 |
| Engineering | Priya Menon | 120000 |
| Marketing | Tarun Joshi | 110000 |
| Marketing | Nikita Bose | 72000 |
| Sales | Manish Yadav | 105000 |
| Sales | Ritu Singh | 65000 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · First Orders Delivered

**Level:** 🔴 Hard · **Type:** Situation-based · **Practice link:** Similar to LeetCode 1174 – Immediate Food Delivery II · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Of all customers who have ordered, what percentage had their **first order delivered**?
Return it as `first_order_delivered_pct`, rounded to 2 decimals.

**Expected output:**

| first_order_delivered_pct |
|---|
| 90.0 |


---

✅ Done? Check your work in [Answers/Day-29/answers.md](../../Answers/Day-29/answers.md)

