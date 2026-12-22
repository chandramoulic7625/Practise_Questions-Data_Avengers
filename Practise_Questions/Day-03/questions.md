# Day-03 — Strings & Filtering

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | String methods, slicing | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | AND / OR, IN, BETWEEN, LIKE | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Reverse the Words](#py-1) — Easy · Direct
- 🐍 [PY-2 · Clean Palindrome Check](#py-2) — Medium · Indirect
- 🐍 [PY-3 · Longest Common SKU Prefix](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · Mid-range Products](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Metro Customers](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Q1 Metro Sign-ups](#sql-3) — Medium · Situation-based
- 🗄️ [SQL-4 · Invalid Emails](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Reverse the Words

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 151 – Reverse Words in a String

Write `reverse_words(s)` that returns the words of a sentence in reverse order, separated by a single space.
The input may have extra spaces at the start, at the end or between words.

**Input** — run this first:

```python
# Raw text typed into the search box (note the extra spaces)
search_text = "  data   science is fun "
one_word = "SQL"
```

**Test** — run this after writing your function:

```python
print(repr(reverse_words(search_text)))
print(repr(reverse_words(one_word)))
```

**Expected output:**

```text
'fun is science data'
'SQL'
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Clean Palindrome Check

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 125 – Valid Palindrome

A product code is called *mirror-safe* if it reads the same forwards and backwards after removing every
character that is not a letter or digit and ignoring case.

Write `is_mirror_safe(code)` that returns `True` or `False`.

**Input** — run this first:

```python
# Product codes to check
codes = ["A man, a plan, a canal: Panama", "AB-12-ba", "race a car"]
```

**Test** — run this after writing your function:

```python
for code in codes:
    print(repr(code), "->", is_mirror_safe(code))
```

**Expected output:**

```text
'A man, a plan, a canal: Panama' -> True
'AB-12-ba' -> False
'race a car' -> False
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Longest Common SKU Prefix

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 14 – Longest Common Prefix

Write `common_prefix(codes)` that returns the longest prefix shared by **all** strings in the list.
Return an empty string if there is none.

**Input** — run this first:

```python
# SKU code batches from the warehouse
electronics_skus = ["ELEC-101", "ELEC-102", "ELEC-1099"]
mixed_skus = ["HOME-1", "STAT-2"]
single_sku = ["SKU"]
```

**Test** — run this after writing your function:

```python
print(repr(common_prefix(electronics_skus)))
print(repr(common_prefix(mixed_skus)))
print(repr(common_prefix(single_sku)))
```

**Expected output:**

```text
'ELEC-10'
''
'SKU'
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Mid-range Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return `product_name` and `price` of products priced **between 200 and 1000 (both inclusive)**, ordered by price.

**Expected output:**

| product_name | price |
|---|---|
| Notebook Pack | 249 |
| Coffee Mug | 349 |
| Water Bottle | 499 |
| Wireless Mouse | 799 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Metro Customers

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return the `name` and `city` of customers who live in **Mumbai** or **Bengaluru**, ordered by `name`.
Use `IN`.

**Expected output:**

| name | city |
|---|---|
| Aarav Mehta | Mumbai |
| Arjun Nair | Bengaluru |
| Isha Patel | Mumbai |
| Kabir Khan | Bengaluru |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Q1 Metro Sign-ups

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Marketing is planning a thank-you campaign for customers who **signed up in Q1 2025 (January to March)**
and live in **Delhi or Mumbai**.

Return `name`, `city` and `signup_date`, ordered by `signup_date`.

**Expected output:**

| name | city | signup_date |
|---|---|---|
| Aarav Mehta | Mumbai | 2025-01-05 |
| Diya Sharma | Delhi | 2025-01-12 |
| Isha Patel | Mumbai | 2025-02-14 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Invalid Emails

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1517 – Find Users With Valid E-Mails · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

An email is considered valid only if it has some text, then `@`, then some text, then a `.`, then some text
(for example `name@site.com`). A missing email is also invalid.

Return `customer_id`, `name` and `email` of customers with an **invalid** email, ordered by `customer_id`.

**Expected output:**

| customer_id | name | email |
|---|---|---|
| 3 | Kabir Khan | NULL |
| 7 | Arjun Nair | arjun.nair@gmail |
| 9 | Vikram Rao | NULL |


---

✅ Done? Check your work in [Answers/Day-03/answers.md](../../Answers/Day-03/answers.md)

