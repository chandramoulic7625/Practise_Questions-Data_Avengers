# Day-06 — Dictionaries & Grouping

**Python topic:** Dictionaries  
**SQL topic:** GROUP BY, HAVING  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Word Frequency | Easy | Python | Direct |
| Q2 | Customers per City | Easy | SQL | Direct |
| Q3 | Orders by Status | Easy | SQL | Data-based |
| Q4 | Team Lists | Medium | Python | Situation-based |
| Q5 | Loyal Customers | Medium | SQL | Indirect |
| Q6 | Group Anagrams | Hard | Python | Tricky |
| Q7 | Premium Categories | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Word Frequency

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `word_count(text)` that returns a dictionary of how many times each word appears. Ignore case.

**Examples:**

```python
>>> word_count('Data beats opinion and data beats guesswork')
{'data': 2, 'beats': 2, 'opinion': 1, 'and': 1, 'guesswork': 1}
```

---

### Q2. Customers per City

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Orders by Status

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

Return each order `status` with the number of orders as `order_count`, ordered by `order_count` descending.

**Expected output:**

| status | order_count |
|---|---|
| delivered | 15 |
| cancelled | 2 |
| pending | 2 |
| returned | 1 |

---

### Q4. Team Lists

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

HR stores data as `{employee: department}`. Write `team_lists(mapping)` that returns `{department: [employees]}`
with each employee list sorted alphabetically.

**Examples:**

```python
>>> team_lists({'Riya': 'Analytics', 'Ali': 'Sales', 'Om': 'Analytics', 'Bea': 'Sales', 'Jo': 'HR'})
{'Analytics': ['Om', 'Riya'], 'Sales': ['Ali', 'Bea'], 'HR': ['Jo']}
```

---

### Q5. Loyal Customers

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect · **Practice link:** Similar to LeetCode 596 – Classes More Than 5 Students

A customer is called *loyal* when they have placed **more than 2 orders** (of any status).
Return `customer_id` and `order_count` for loyal customers.

**Expected output:**

| customer_id | order_count |
|---|---|
| 1 | 4 |
| 2 | 3 |

---

### Q6. Group Anagrams

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 49 – Group Anagrams

Write `group_anagrams(words)` that groups words which are anagrams of each other.
Return a list of groups where each group is sorted alphabetically and the groups themselves are sorted.

**Examples:**

```python
>>> group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
[['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
```

---

### Q7. Premium Categories

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Considering **only active products**, return each `category` with `product_count` and `avg_price` (rounded to 2 decimals),
but keep only categories that have **at least 3 active products** and an average price **above 1000**.

**Expected output:**

| category | product_count | avg_price |
|---|---|---|
| Electronics | 4 | 1699.0 |

