# Day-03 — Strings & Filtering

**Python topic:** String methods, slicing  
**SQL topic:** AND / OR, IN, BETWEEN, LIKE  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Reverse the Words | Easy | Python | Direct |
| Q2 | Mid-range Products | Easy | SQL | Direct |
| Q3 | Metro Customers | Easy | SQL | Data-based |
| Q4 | Clean Palindrome Check | Medium | Python | Indirect |
| Q5 | Q1 Metro Sign-ups | Medium | SQL | Situation-based |
| Q6 | Longest Common SKU Prefix | Hard | Python | Tricky |
| Q7 | Invalid Emails | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Reverse the Words

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 151 – Reverse Words in a String

Write `reverse_words(s)` that returns the words of a sentence in reverse order, separated by a single space.
The input may have extra spaces at the start, at the end or between words.

**Examples:**

```python
>>> reverse_words('  data   science is fun ')
'fun is science data'
>>> reverse_words('SQL')
'SQL'
```

---

### Q2. Mid-range Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `product_name` and `price` of products priced **between 200 and 1000 (both inclusive)**, ordered by price.

**Expected output:**

| product_name | price |
|---|---|
| Notebook Pack | 249 |
| Coffee Mug | 349 |
| Water Bottle | 499 |
| Wireless Mouse | 799 |

---

### Q3. Metro Customers

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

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

### Q4. Clean Palindrome Check

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect · **Practice link:** LeetCode 125 – Valid Palindrome

A product code is called *mirror-safe* if it reads the same forwards and backwards after removing every
character that is not a letter or digit and ignoring case.

Write `is_mirror_safe(code)` that returns `True` or `False`.

**Examples:**

```python
>>> is_mirror_safe('A man, a plan, a canal: Panama')
True
>>> is_mirror_safe('AB-12-ba')
False
>>> is_mirror_safe('race a car')
False
```

---

### Q5. Q1 Metro Sign-ups

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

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

### Q6. Longest Common SKU Prefix

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 14 – Longest Common Prefix

Write `common_prefix(codes)` that returns the longest prefix shared by **all** strings in the list.
Return an empty string if there is none.

**Examples:**

```python
>>> common_prefix(['ELEC-101', 'ELEC-102', 'ELEC-1099'])
'ELEC-10'
>>> common_prefix(['HOME-1', 'STAT-2'])
''
>>> common_prefix(['SKU'])
'SKU'
```

---

### Q7. Invalid Emails

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1517 – Find Users With Valid E-Mails

An email is considered valid only if it has some text, then `@`, then some text, then a `.`, then some text
(for example `name@site.com`). A missing email is also invalid.

Return `customer_id`, `name` and `email` of customers with an **invalid** email, ordered by `customer_id`.

**Expected output:**

| customer_id | name | email |
|---|---|---|
| 3 | Kabir Khan | NULL |
| 7 | Arjun Nair | arjun.nair@gmail |
| 9 | Vikram Rao | NULL |

