# Day-08 — Functions & INNER JOIN

**Python topic:** Functions, default arguments, *args  
**SQL topic:** INNER JOIN (2 and 3 tables)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Final Price with Defaults | Easy | Python | Direct |
| Q2 | June Orders with Names | Easy | SQL | Direct |
| Q3 | Employees with Department | Easy | SQL | Data-based |
| Q4 | Average Rating, Any Number of Inputs | Medium | Python | Indirect |
| Q5 | Revenue by Category | Medium | SQL | Situation-based |
| Q6 | The Shared Shopping Cart Bug | Hard | Python | Tricky |
| Q7 | Top Spender | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Final Price with Defaults

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `final_price(price, discount=0, tax=0.18)` that applies the discount percentage first and then the tax rate.
Return the result rounded to 2 decimals.

**Examples:**

```python
>>> final_price(1000)
1180.0
>>> final_price(1000, 10)
1062.0
>>> final_price(1000, discount=10, tax=0.05)
945.0
```

---

### Q2. June Orders with Names

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `order_id`, the customer's `name` and `order_date` for every order placed in **June 2025**, ordered by `order_id`.

**Expected output:**

| order_id | name | order_date |
|---|---|---|
| 1017 | Vikram Rao | 2025-06-03 |
| 1018 | Neha Gupta | 2025-06-10 |
| 1019 | Meera Iyer | 2025-06-18 |
| 1020 | Kabir Khan | 2025-06-25 |

---

### Q3. Employees with Department

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

Return each employee's `name` with their `department_name`, ordered by `emp_id`.
Only employees who belong to a department should appear.

**Expected output:**

| name | department_name |
|---|---|
| Anita Desai | Analytics |
| Rahul Verma | Analytics |
| Sneha Kulkarni | Analytics |
| Karan Malhotra | Engineering |
| Priya Menon | Engineering |
| Farhan Sheikh | Engineering |
| Lakshmi Rao | Engineering |
| Tarun Joshi | Marketing |
| Nikita Bose | Marketing |
| Manish Yadav | Sales |
| Ritu Singh | Sales |
| Deepak Jain | Sales |

---

### Q4. Average Rating, Any Number of Inputs

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

Ratings arrive one by one, and the number of ratings is not fixed. Write `average_rating(*ratings)` that returns the
average rounded to 1 decimal, or `0` when no rating was passed.

**Examples:**

```python
>>> average_rating(4, 5, 3)
4.0
>>> average_rating(5)
5.0
>>> average_rating()
0
```

---

### Q5. Revenue by Category

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

The category managers want to know how much each category has sold across **all** order lines.
Return `category` and `revenue` (`quantity × unit_price`), highest revenue first.

**Expected output:**

| category | revenue |
|---|---|
| Electronics | 25834 |
| Home | 10334 |
| Stationery | 5868 |

---

### Q6. The Shared Shopping Cart Bug

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

A teammate wrote this function. Calling it twice for two **different** customers returns `['pen', 'book']` the second time.

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart
```

Explain the bug and write a fixed `add_item(item, cart=None)` so that each call without a cart starts a new cart.

**Examples:**

```python
>>> add_item('pen')
['pen']
>>> add_item('book')
['book']
>>> add_item('mug', ['lamp'])
['lamp', 'mug']
```

---

### Q7. Top Spender

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Find the customer who spent the most on **delivered** orders.
Return `name` and `total_spent` (sum of `quantity × unit_price`).

**Expected output:**

| name | total_spent |
|---|---|
| Aarav Mehta | 7988 |

