# Day-13 — Two Pointers & String Functions

**Python topic:** Two pointers, sliding window  
**SQL topic:** UPPER, LOWER, LENGTH, SUBSTR, INSTR, TRIM, concatenation  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Is Subsequence | Easy | Python | Direct |
| Q2 | Name Formatting | Easy | SQL | Direct |
| Q3 | Email Domains | Easy | SQL | Data-based |
| Q4 | Best k-day Sales Window | Medium | Python | Data-based |
| Q5 | Gift Pair within Budget | Medium | Python | Indirect |
| Q6 | Longest Unique Streak of Characters | Hard | Python | Tricky |
| Q7 | Fix the Names | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Is Subsequence

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 392 – Is Subsequence

Write `is_subsequence(s, t)` that returns `True` if all characters of `s` appear in `t` in the same order
(not necessarily next to each other).

**Examples:**

```python
>>> is_subsequence('sql', 'structured query language')
True
>>> is_subsequence('axc', 'ahbgdc')
False
```

---

### Q2. Name Formatting

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Email Domains

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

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

### Q4. Best k-day Sales Window

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 643 – Maximum Average Subarray I

Write `best_window(sales, k)` that returns the **highest average** of any `k` consecutive days, rounded to 2 decimals.
Use a sliding window (do not re-sum every window).

**Examples:**

```python
>>> best_window([1, 12, -5, -6, 50, 3], 4)
12.75
>>> best_window([12000, 15000, 11000, 18000, 17500, 21000, 9000], 3)
18833.33
```

---

### Q5. Gift Pair within Budget

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect · **Practice link:** LeetCode 167 – Two Sum II (Input Array Is Sorted)

Product prices are **sorted ascending**. Find two different products whose prices add up exactly to `budget`.
Write `gift_pair(prices, budget)` that returns their **1-based** positions, using two pointers (no dictionary).

**Examples:**

```python
>>> gift_pair([2, 7, 11, 15], 9)
[1, 2]
>>> gift_pair([149, 249, 349, 799, 1299], 1048)
[2, 4]
```

---

### Q6. Longest Unique Streak of Characters

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 3 – Longest Substring Without Repeating Characters

Write `longest_unique(s)` that returns the length of the longest substring with **no repeating characters**.

**Examples:**

```python
>>> longest_unique('abcabcbb')
3
>>> longest_unique('bbbbb')
1
>>> longest_unique('pwwkew')
3
>>> longest_unique('')
0
```

---

### Q7. Fix the Names

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1667 – Fix Names in a Table

Customer names must be shown in proper case: first letter of **each word** upper case, the rest lower case
(every name has exactly two words). City names must have no extra spaces.
Return `customer_id`, `fixed_name` and `fixed_city`, for the customers whose name or city actually needed fixing.

**Expected output:**

| customer_id | fixed_name | fixed_city |
|---|---|---|
| 11 | Aditya Verma | Pune |

