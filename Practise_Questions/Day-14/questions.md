# Day-14 — Week 2 Revision

**Python topic:** Mixed: functions, comprehensions, errors, algorithms  
**SQL topic:** Mixed: joins, CASE, string functions  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | All Positive? | Easy | Python | Direct |
| Q2 | Recent Hires | Easy | SQL | Direct |
| Q3 | Price Lookup | Easy | Python | Data-based |
| Q4 | Average Order Value by Channel | Medium | SQL | Situation-based |
| Q5 | Majority Vote | Medium | Python | Data-based |
| Q6 | Merge Meeting Slots | Hard | Python | Tricky |
| Q7 | Multi-category Buyers | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. All Positive?

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `all_positive(values)` that returns `True` only if every value is greater than 0. Use the built-in `all()`.

**Examples:**

```python
>>> all_positive([3, 8, 1])
True
>>> all_positive([3, 0, 1])
False
>>> all_positive([])
True
```

---

### Q2. Recent Hires

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `name`, `department_name` and `hire_date` of employees hired **on or after 2022-01-01**, ordered by `hire_date`.

**Expected output:**

| name | department_name | hire_date |
|---|---|---|
| Sneha Kulkarni | Analytics | 2022-01-10 |
| Nikita Bose | Marketing | 2022-08-16 |
| Lakshmi Rao | Engineering | 2023-02-01 |
| Ritu Singh | Sales | 2023-05-05 |
| Deepak Jain | Sales | 2024-03-11 |

---

### Q3. Price Lookup

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `price_lookup(products, prices)` that pairs two equal-length lists into a `{product: price}` dictionary.

**Examples:**

```python
>>> price_lookup(['mouse', 'hub', 'lamp'], [799, 1599, 1299])
{'mouse': 799, 'hub': 1599, 'lamp': 1299}
```

---

### Q4. Average Order Value by Channel

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Is the app or the website bringing bigger baskets? For **delivered** orders only, return `channel`, `orders`
and `avg_order_value` (average order total, rounded to 2 decimals).

**Expected output:**

| channel | orders | avg_order_value |
|---|---|---|
| app | 10 | 2175.2 |
| web | 5 | 2438.2 |

---

### Q5. Majority Vote

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 169 – Majority Element

In a poll, one option received **more than half** of all votes. Write `majority(votes)` that returns it.
Bonus: solve it in O(1) extra space.

**Examples:**

```python
>>> majority(['app', 'web', 'app', 'app', 'store'])
'app'
>>> majority([2, 2, 1, 1, 1, 2, 2])
2
```

---

### Q6. Merge Meeting Slots

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 56 – Merge Intervals

Meeting slots are `[start, end]` pairs (not sorted). Write `merge_slots(slots)` that merges overlapping slots
(touching slots like `[1,4]` and `[4,5]` also merge) and returns them sorted.

**Examples:**

```python
>>> merge_slots([[8, 10], [1, 3], [2, 6], [15, 18]])
[[1, 6], [8, 10], [15, 18]]
>>> merge_slots([[1, 4], [4, 5]])
[[1, 5]]
```

---

### Q7. Multi-category Buyers

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return the `name` of customers who have bought products from **at least 2 different categories**
(any order status), with the number of categories as `categories`. Order by `categories` descending, then name.

**Expected output:**

| name | categories |
|---|---|
| Aarav Mehta | 3 |
| Isha Patel | 3 |
| Neha Gupta | 3 |
| Rohan Das | 3 |
| Diya Sharma | 2 |
| Kabir Khan | 2 |
| Meera Iyer | 2 |

