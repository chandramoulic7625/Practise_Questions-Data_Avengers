# Day-01 — Warm-up: Conditions & Basic SELECT

**Python topic:** Variables, operators, if-elif-else  
**SQL topic:** SELECT, WHERE, NULL comparisons  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Discount Tier | Easy | Python | Direct |
| Q2 | Electronics Catalogue | Easy | SQL | Direct |
| Q3 | Delhi Sign-ups | Easy | SQL | Data-based |
| Q4 | Delivery Fee Calculator | Medium | Python | Situation-based |
| Q5 | Orders Needing Follow-up | Medium | SQL | Indirect |
| Q6 | Days in a Month | Hard | Python | Tricky |
| Q7 | Not Referred by Customer 1 | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Discount Tier

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Avenger Mart gives a discount based on the bill amount:

| Bill amount | Discount |
|---|---|
| 5000 or more | 20% |
| 2000 – 4999 | 10% |
| 500 – 1999 | 5% |
| below 500 | 0% |

Write a function `discount_percent(amount)` that returns the discount percentage as an integer.

**Examples:**

```python
>>> discount_percent(6000)
20
>>> discount_percent(2000)
10
>>> discount_percent(499)
0
```

---

### Q2. Electronics Catalogue

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct · **Practice link:** Similar to LeetCode 1757 – Recyclable and Low Fat Products

Write a query to list the `product_name` and `price` of every product in the **Electronics** category, cheapest first.

**Expected output:**

| product_name | price |
|---|---|
| Wireless Mouse | 799 |
| USB-C Hub | 1599 |
| Laptop Stand | 1899 |
| Mechanical Keyboard | 2499 |

---

### Q3. Delhi Sign-ups

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

The Delhi city team wants to call every customer from **Delhi**.
Return the `name` and `signup_date` of these customers, ordered by `signup_date`.

**Expected output:**

| name | signup_date |
|---|---|
| Diya Sharma | 2025-01-12 |
| Sara Ali | 2025-04-02 |
| Neha Gupta | 2025-05-05 |

---

### Q4. Delivery Fee Calculator

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Delivery fee rules at Avenger Mart:

1. Members (`is_member=True`) never pay any delivery fee.
2. Otherwise the base fee is ₹40, but it is **waived** when `order_value >= 499`.
3. Non-members also pay a distance surcharge of ₹5 for **every km beyond 5 km** — even when the base fee is waived.

Write `delivery_fee(order_value, distance_km, is_member)` that returns the total fee.

**Examples:**

```python
>>> delivery_fee(300, 3, False)
40
>>> delivery_fee(600, 8, False)
15
>>> delivery_fee(200, 10, True)
0
>>> delivery_fee(499, 5, False)
0
```

---

### Q5. Orders Needing Follow-up

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

The support team only follows up on orders that are **neither successfully completed nor cancelled** —
the ones still in progress or sent back by the customer.

Return `order_id` and `status` of these orders, ordered by `order_id`.

**Expected output:**

| order_id | status |
|---|---|
| 1006 | returned |
| 1010 | pending |
| 1019 | pending |

---

### Q6. Days in a Month

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `days_in_month(year, month)` that returns how many days the given month has.

Leap-year rule: a year is a leap year if it is divisible by 4, **except** century years (divisible by 100),
which are leap years only if they are also divisible by 400.

**Examples:**

```python
>>> days_in_month(2024, 2)
29
>>> days_in_month(1900, 2)
28
>>> days_in_month(2000, 2)
29
>>> days_in_month(2025, 4)
30
```

---

### Q7. Not Referred by Customer 1

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 584 – Find Customer Referee

Return the `name` of every customer who was **not** referred by customer 1, ordered by `customer_id`.

Customers who were not referred by anyone must also be included.

**Expected output:**

| name |
|---|
| Aarav Mehta |
| Isha Patel |
| Rohan Das |
| Meera Iyer |
| Arjun Nair |
| Sara Ali |
| Vikram Rao |
| Neha Gupta |
| aditya verma |
| Pooja Reddy |

