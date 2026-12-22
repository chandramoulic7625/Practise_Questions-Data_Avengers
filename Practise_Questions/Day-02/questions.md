# Day-02 — Loops & Sorting

**Python topic:** for / while loops, range  
**SQL topic:** ORDER BY, LIMIT, DISTINCT  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Fizz Buzz Sale Tags | Easy | Python | Direct |
| Q2 | Unique Customer Cities | Easy | SQL | Direct |
| Q3 | Top 3 Expensive Products | Easy | SQL | Direct |
| Q4 | Running Revenue | Medium | Python | Data-based |
| Q5 | Latest App Orders | Medium | SQL | Indirect |
| Q6 | Longest Step Streak | Hard | Python | Situation-based |
| Q7 | Second Highest Salary | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Fizz Buzz Sale Tags

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 412 – Fizz Buzz

For every number from 1 to `n`, create a tag:
- `"FizzBuzz"` if divisible by both 3 and 5
- `"Fizz"` if divisible by 3 only
- `"Buzz"` if divisible by 5 only
- otherwise the number itself as a string

Write `fizz_buzz(n)` that returns the list of tags.

**Examples:**

```python
>>> fizz_buzz(15)
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```

---

### Q2. Unique Customer Cities

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return every distinct `city` from the `customers` table in alphabetical order.

**Expected output:**

| city |
|---|
|  Pune |
| Bengaluru |
| Chennai |
| Delhi |
| Hyderabad |
| Kolkata |
| Mumbai |

---

### Q3. Top 3 Expensive Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return the `product_name` and `price` of the 3 most expensive products, highest price first.

**Expected output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |

---

### Q4. Running Revenue

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 1480 – Running Sum of 1d Array

Given a list of daily revenues, return a list where each element is the total revenue **up to and including** that day.

**Examples:**

```python
>>> running_sum([12000, 15000, 11000, 18000])
[12000, 27000, 38000, 56000]
>>> running_sum([5])
[5]
```

---

### Q5. Latest App Orders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

The app team wants to look at the **five most recent** orders that came through their channel.
Return `order_id`, `order_date` and `status`, newest first.

**Expected output:**

| order_id | order_date | status |
|---|---|---|
| 1020 | 2025-06-25 | delivered |
| 1018 | 2025-06-10 | delivered |
| 1016 | 2025-05-28 | delivered |
| 1015 | 2025-05-15 | cancelled |
| 1013 | 2025-04-20 | delivered |

---

### Q6. Longest Step Streak

**Level:** 🔴 Hard · **Language:** Python · **Type:** Situation-based · **Practice link:** Similar to LeetCode 485 – Max Consecutive Ones

A fitness app stores daily step counts. Write `longest_streak(steps, goal)` that returns the length of the
**longest run of consecutive days** on which the step count was at least `goal`.

**Examples:**

```python
>>> longest_streak([8000, 12000, 10500, 4000, 11000, 10000, 10001, 9999], 10000)
3
>>> longest_streak([500, 600], 10000)
0
```

---

### Q7. Second Highest Salary

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 176 – Second Highest Salary

Return the **second highest distinct salary** from `employees` as `second_highest_salary`.

Watch out: two employees may share the same salary, and some salaries are missing.

**Expected output:**

| second_highest_salary |
|---|
| 160000 |

