# Day-07 — Week 1 Revision

**Python topic:** Mixed: strings, lists, dicts, conditions  
**SQL topic:** Mixed: filters, aggregates, GROUP BY  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Count Vowels | Easy | Python | Direct |
| Q2 | Discontinued Products | Easy | SQL | Direct |
| Q3 | Celsius to Fahrenheit | Easy | Python | Data-based |
| Q4 | Orders per Month | Medium | SQL | Situation-based |
| Q5 | GST Bill | Medium | Python | Data-based |
| Q6 | Two Sum Budget | Hard | Python | Tricky |
| Q7 | Shared Cities | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Count Vowels

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `count_vowels(text)` that returns how many vowels (a, e, i, o, u — any case) are in the text.

**Examples:**

```python
>>> count_vowels('Data Avengers Assemble')
8
>>> count_vowels('SQL')
0
```

---

### Q2. Discontinued Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return the `product_name` of every product that is **no longer active**.

**Expected output:**

| product_name |
|---|
| Water Bottle |

---

### Q3. Celsius to Fahrenheit

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `to_fahrenheit(temps)` that converts a list of Celsius temperatures to Fahrenheit (F = C × 9/5 + 32),
rounded to 1 decimal.

**Examples:**

```python
>>> to_fahrenheit([0, 36.6, -40, 25])
[32.0, 97.9, -40.0, 77.0]
```

---

### Q4. Orders per Month

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Management wants an order trend. Return each month as `month` (format `YYYY-MM`) with its number of orders as `orders`, in month order.

Hint: the first 7 characters of `order_date` give the month.

**Expected output:**

| month | orders |
|---|---|
| 2025-01 | 2 |
| 2025-02 | 3 |
| 2025-03 | 4 |
| 2025-04 | 4 |
| 2025-05 | 3 |
| 2025-06 | 4 |

---

### Q5. GST Bill

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based

Write `bill(prices, cart)` where `prices` is `{product: unit_price}` and `cart` is a list of `(product, qty)`.
Return the total bill **including 18% GST**, rounded to 2 decimals. Skip products that are not in `prices`.

**Examples:**

```python
>>> bill({'mug': 349, 'pen': 149}, [('mug', 2), ('pen', 1), ('lamp', 3)])
999.46
```

---

### Q6. Two Sum Budget

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 1 – Two Sum

Given a list of product prices and a `budget`, return the **indices** of the two products whose prices add up
exactly to the budget. Exactly one answer exists; you may not use the same product twice. Aim for one pass with a dictionary.

**Examples:**

```python
>>> two_sum([2, 7, 11, 15], 9)
[0, 1]
>>> two_sum([3, 2, 4], 6)
[1, 2]
>>> two_sum([3, 3], 6)
[0, 1]
```

---

### Q7. Shared Cities

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return the cities that have **more than one** customer, with the count as `customers`.
Remove leading/trailing spaces from city names before grouping. Order by city.

**Expected output:**

| city | customers |
|---|---|
| Bengaluru | 2 |
| Delhi | 3 |
| Hyderabad | 2 |
| Mumbai | 2 |

