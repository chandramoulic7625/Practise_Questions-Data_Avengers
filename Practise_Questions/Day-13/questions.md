# Day-13 — Two Pointers & String Functions

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Two pointers, sliding window | 4 (1 Easy · 2 Medium · 1 Hard) |
| 🗄️ **SQL** | UPPER, LOWER, LENGTH, SUBSTR, INSTR, TRIM, concatenation | 3 (2 Easy · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Is Subsequence](#py-1) — Easy · Direct
- 🐍 [PY-2 · Best k-day Sales Window](#py-2) — Medium · Data-based
- 🐍 [PY-3 · Gift Pair within Budget](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Longest Unique Streak of Characters](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Name Formatting](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Email Domains](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Fix the Names](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Is Subsequence

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 392 – Is Subsequence

Write `is_subsequence(s, t)` that returns `True` if all characters of `s` appear in `t` in the same order
(not necessarily next to each other).

**Input** — run this first:

```python
# Input data
s_1 = 'sql'
t_1 = 'structured query language'
s_2 = 'axc'
t_2 = 'ahbgdc'
```

**Test** — run this after writing your function:

```python
print(is_subsequence(s_1, t_1))
print(is_subsequence(s_2, t_2))
```

**Expected output:**

```text
True
False
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Best k-day Sales Window

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 643 – Maximum Average Subarray I

Write `best_window(sales, k)` that returns the **highest average** of any `k` consecutive days, rounded to 2 decimals.
Use a sliding window (do not re-sum every window).

**Input** — run this first:

```python
# Input data
sales_1 = [1, 12, -5, -6, 50, 3]
sales_2 = [12000, 15000, 11000, 18000, 17500, 21000, 9000]
```

**Test** — run this after writing your function:

```python
print(best_window(sales_1, 4))
print(best_window(sales_2, 3))
```

**Expected output:**

```text
12.75
18833.33
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Gift Pair within Budget

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 167 – Two Sum II (Input Array Is Sorted)

Product prices are **sorted ascending**. Find two different products whose prices add up exactly to `budget`.
Write `gift_pair(prices, budget)` that returns their **1-based** positions, using two pointers (no dictionary).

**Input** — run this first:

```python
# Input data
prices_1 = [2, 7, 11, 15]
prices_2 = [149, 249, 349, 799, 1299]
```

**Test** — run this after writing your function:

```python
print(gift_pair(prices_1, 9))
print(gift_pair(prices_2, 1048))
```

**Expected output:**

```text
[1, 2]
[2, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Longest Unique Streak of Characters

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 3 – Longest Substring Without Repeating Characters

Write `longest_unique(s)` that returns the length of the longest substring with **no repeating characters**.

**Input** — run this first:

```python
# Input data
s_1 = 'abcabcbb'
s_2 = 'bbbbb'
s_3 = 'pwwkew'
s_4 = ''
```

**Test** — run this after writing your function:

```python
print(longest_unique(s_1))
print(longest_unique(s_2))
print(longest_unique(s_3))
print(longest_unique(s_4))
```

**Expected output:**

```text
3
1
3
0
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Name Formatting

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return each customer's name in upper case as `name_upper` and the number of characters in the name as `name_length`.
Order by `customer_id`.

**Expected output:**

| name_upper | name_length |
|---|---|
| AARAV MEHTA | 11 |
| DIYA SHARMA | 11 |
| KABIR KHAN | 10 |
| ISHA PATEL | 10 |
| ROHAN DAS | 9 |
| MEERA IYER | 10 |
| ARJUN NAIR | 10 |
| SARA ALI | 8 |
| VIKRAM RAO | 10 |
| NEHA GUPTA | 10 |
| ADITYA VERMA | 12 |
| POOJA REDDY | 11 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Email Domains

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

For customers who have an email, return `name` and the part after `@` as `domain`, ordered by `customer_id`.

**Expected output:**

| name | domain |
|---|---|
| Aarav Mehta | gmail.com |
| Diya Sharma | yahoo.com |
| Isha Patel | gmail.com |
| Rohan Das | outlook.com |
| Meera Iyer | gmail.com |
| Arjun Nair | gmail |
| Sara Ali | yahoo.com |
| Neha Gupta | gmail.com |
| aditya verma | GMAIL.COM |
| Pooja Reddy | gmail.com |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Fix the Names

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1667 – Fix Names in a Table · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Customer names must be shown in proper case: first letter of **each word** upper case, the rest lower case
(every name has exactly two words). City names must have no extra spaces.
Return `customer_id`, `fixed_name` and `fixed_city`, for the customers whose name or city actually needed fixing.

**Expected output:**

| customer_id | fixed_name | fixed_city |
|---|---|---|
| 11 | Aditya Verma | Pune |


---

✅ Done? Check your work in [Answers/Day-13/answers.md](../../Answers/Day-13/answers.md)

