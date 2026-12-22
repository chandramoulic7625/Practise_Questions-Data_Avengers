# Day-06 — Dictionaries & Grouping

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Dictionaries | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | GROUP BY, HAVING | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Word Frequency](#py-1) — Easy · Direct
- 🐍 [PY-2 · Team Lists](#py-2) — Medium · Situation-based
- 🐍 [PY-3 · Group Anagrams](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · Customers per City](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Orders by Status](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Loyal Customers](#sql-3) — Medium · Indirect
- 🗄️ [SQL-4 · Premium Categories](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Word Frequency

**Level:** 🟢 Easy · **Type:** Direct

Write `word_count(text)` that returns a dictionary of how many times each word appears. Ignore case.

**Input** — run this first:

```python
# Input data
text = 'Data beats opinion and data beats guesswork'
```

**Test** — run this after writing your function:

```python
print(word_count(text))
```

**Expected output:**

```text
{'data': 2, 'beats': 2, 'opinion': 1, 'and': 1, 'guesswork': 1}
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Team Lists

**Level:** 🟠 Medium · **Type:** Situation-based

HR stores data as `{employee: department}`. Write `team_lists(mapping)` that returns `{department: [employees]}`
with each employee list sorted alphabetically.

**Input** — run this first:

```python
# Input data
mapping = {'Riya': 'Analytics', 'Ali': 'Sales', 'Om': 'Analytics', 'Bea': 'Sales', 'Jo': 'HR'}
```

**Test** — run this after writing your function:

```python
print(team_lists(mapping))
```

**Expected output:**

```text
{'Analytics': ['Om', 'Riya'], 'Sales': ['Ali', 'Bea'], 'HR': ['Jo']}
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Group Anagrams

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 49 – Group Anagrams

Write `group_anagrams(words)` that groups words which are anagrams of each other.
Return a list of groups where each group is sorted alphabetically and the groups themselves are sorted.

**Input** — run this first:

```python
# Input data
words = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
```

**Test** — run this after writing your function:

```python
print(group_anagrams(words))
```

**Expected output:**

```text
[['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Customers per City

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return each `city` with its number of customers as `customers`, highest count first; break ties alphabetically by city.

**Expected output:**

| city | customers |
|---|---|
| Delhi | 3 |
| Bengaluru | 2 |
| Hyderabad | 2 |
| Mumbai | 2 |
|  Pune | 1 |
| Chennai | 1 |
| Kolkata | 1 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Orders by Status

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Return each order `status` with the number of orders as `order_count`, ordered by `order_count` descending.

**Expected output:**

| status | order_count |
|---|---|
| delivered | 15 |
| cancelled | 2 |
| pending | 2 |
| returned | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Loyal Customers

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** Similar to LeetCode 596 – Classes More Than 5 Students · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

A customer is called *loyal* when they have placed **more than 2 orders** (of any status).
Return `customer_id` and `order_count` for loyal customers.

**Expected output:**

| customer_id | order_count |
|---|---|
| 1 | 4 |
| 2 | 3 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Premium Categories

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Considering **only active products**, return each `category` with `product_count` and `avg_price` (rounded to 2 decimals),
but keep only categories that have **at least 3 active products** and an average price **above 1000**.

**Expected output:**

| category | product_count | avg_price |
|---|---|---|
| Electronics | 4 | 1699.0 |


---

✅ Done? Check your work in [Answers/Day-06/answers.md](../../Answers/Day-06/answers.md)

