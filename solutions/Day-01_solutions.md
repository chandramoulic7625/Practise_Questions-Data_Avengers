# Day-01 — Solutions

Questions: [../Practise_Questions/Day-01/questions.md](../Practise_Questions/Day-01/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Discount Tier

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def discount_percent(amount):
    if amount >= 5000:
        return 20
    elif amount >= 2000:
        return 10
    elif amount >= 500:
        return 5
    return 0
```

**Verified output:**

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

```sql
SELECT product_name, price
FROM products
WHERE category = 'Electronics'
ORDER BY price;
```

**Output:**

| product_name | price |
|---|---|
| Wireless Mouse | 799 |
| USB-C Hub | 1599 |
| Laptop Stand | 1899 |
| Mechanical Keyboard | 2499 |

---

### Q3. Delhi Sign-ups

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

```sql
SELECT name, signup_date
FROM customers
WHERE city = 'Delhi'
ORDER BY signup_date;
```

**Output:**

| name | signup_date |
|---|---|
| Diya Sharma | 2025-01-12 |
| Sara Ali | 2025-04-02 |
| Neha Gupta | 2025-05-05 |

---

### Q4. Delivery Fee Calculator

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
def delivery_fee(order_value, distance_km, is_member):
    if is_member:
        return 0
    base = 0 if order_value >= 499 else 40
    surcharge = 5 * (distance_km - 5) if distance_km > 5 else 0
    return base + surcharge
```

**Verified output:**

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

```sql
SELECT order_id, status
FROM orders
WHERE status NOT IN ('delivered', 'cancelled')
ORDER BY order_id;
```

**Output:**

| order_id | status |
|---|---|
| 1006 | returned |
| 1010 | pending |
| 1019 | pending |

---

### Q6. Days in a Month

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
def days_in_month(year, month):
    if month == 2:
        leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        return 29 if leap else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31
```

**Verified output:**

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

```sql
SELECT name
FROM customers
WHERE referred_by <> 1 OR referred_by IS NULL
ORDER BY customer_id;
```

**Output:**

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

> 💡 `referred_by <> 1` alone silently drops the NULL rows — NULL compared with anything is unknown, not true.

