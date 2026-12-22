# Day-09 — Comprehensions & LEFT JOIN

**Python topic:** List/dict comprehensions, lambda, sorted with key  
**SQL topic:** LEFT JOIN, anti-join (IS NULL)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Squares of Even Numbers | Easy | Python | Direct |
| Q2 | Customers Who Never Ordered | Easy | SQL | Direct |
| Q3 | Sort Staff by Salary | Easy | Python | Data-based |
| Q4 | Dead Stock | Medium | SQL | Indirect |
| Q5 | High-value Successful Transactions | Medium | Python | Situation-based |
| Q6 | Order Count for Every Customer | Hard | SQL | Tricky |
| Q7 | Transpose a Data Table | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Squares of Even Numbers

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Using a **list comprehension**, write `even_squares(nums)` that returns the squares of the even numbers only.

**Examples:**

```python
>>> even_squares([1, 2, 3, 4, 5, 6])
[4, 16, 36]
>>> even_squares([7, 9])
[]
```

---

### Q2. Customers Who Never Ordered

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct · **Practice link:** LeetCode 183 – Customers Who Never Order

Return the `name` of every customer who has **never placed an order**.

**Expected output:**

| name |
|---|
| aditya verma |
| Pooja Reddy |

---

### Q3. Sort Staff by Salary

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Given a list of `(name, salary)` tuples, write `by_salary(staff)` that returns the names sorted by salary, highest first.
Use `sorted` with a `lambda` key.

**Examples:**

```python
>>> by_salary([('Asha', 52000), ('Ben', 75000), ('Chirag', 61000)])
['Ben', 'Chirag', 'Asha']
```

---

### Q4. Dead Stock

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

The warehouse wants to clear products that have **never appeared in any order**.
Return their `product_id` and `product_name`.

**Expected output:**

| product_id | product_name |
|---|---|
| 108 | Water Bottle |

---

### Q5. High-value Successful Transactions

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Payments arrive as dictionaries. Write `flagged_ids(txns)` that returns the `id`s of transactions with
`amount > 1000` **and** `status == 'success'`, using a single comprehension.

**Examples:**

```python
>>> flagged_ids([{'id': 1, 'amount': 1500, 'status': 'success'}, {'id': 2, 'amount': 900, 'status': 'success'}, {'id': 3, 'amount': 2500, 'status': 'failed'}, {'id': 4, 'amount': 1001, 'status': 'success'}])
[1, 4]
```

---

### Q6. Order Count for Every Customer

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return **every** customer's `name` with their number of orders as `order_count` — customers with no orders must show `0`.
Order by `customer_id`.

**Expected output:**

| name | order_count |
|---|---|
| Aarav Mehta | 4 |
| Diya Sharma | 3 |
| Kabir Khan | 2 |
| Isha Patel | 2 |
| Rohan Das | 2 |
| Meera Iyer | 2 |
| Arjun Nair | 1 |
| Sara Ali | 1 |
| Vikram Rao | 1 |
| Neha Gupta | 2 |
| aditya verma | 0 |
| Pooja Reddy | 0 |

---

### Q7. Transpose a Data Table

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

A table is stored as a list of rows. Write `transpose(rows)` that returns the list of columns.
Solve it in one line (hint: `zip` and unpacking).

**Examples:**

```python
>>> transpose([[1, 2, 3], [4, 5, 6]])
[[1, 4], [2, 5], [3, 6]]
>>> transpose([['id', 'name'], [1, 'Asha'], [2, 'Ben']])
[['id', 1, 2], ['name', 'Asha', 'Ben']]
```

