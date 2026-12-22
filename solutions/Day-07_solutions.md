# Day-07 — Solutions

Questions: [../Practise_Questions/Day-07/questions.md](../Practise_Questions/Day-07/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Count Vowels

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")
```

**Verified output:**

```python
>>> count_vowels('Data Avengers Assemble')
8
>>> count_vowels('SQL')
0
```

---

### Q2. Discontinued Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT product_name
FROM products
WHERE is_active = 0;
```

**Output:**

| product_name |
|---|
| Water Bottle |

---

### Q3. Celsius to Fahrenheit

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
def to_fahrenheit(temps):
    return [round(c * 9 / 5 + 32, 1) for c in temps]
```

**Verified output:**

```python
>>> to_fahrenheit([0, 36.6, -40, 25])
[32.0, 97.9, -40.0, 77.0]
```

---

### Q4. Orders per Month

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT SUBSTR(order_date, 1, 7) AS month,
       COUNT(*) AS orders
FROM orders
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY month;
```

**Output:**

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

```python
def bill(prices, cart):
    subtotal = 0
    for product, qty in cart:
        if product in prices:
            subtotal += prices[product] * qty
    return round(subtotal * 1.18, 2)
```

**Verified output:**

```python
>>> bill({'mug': 349, 'pen': 149}, [('mug', 2), ('pen', 1), ('lamp', 3)])
999.46
```

---

### Q6. Two Sum Budget

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 1 – Two Sum

```python
def two_sum(prices, budget):
    seen = {}
    for i, p in enumerate(prices):
        if budget - p in seen:
            return [seen[budget - p], i]
        seen[p] = i
```

**Verified output:**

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

```sql
SELECT TRIM(city) AS city, COUNT(*) AS customers
FROM customers
GROUP BY TRIM(city)
HAVING COUNT(*) > 1
ORDER BY city;
```

**Output:**

| city | customers |
|---|---|
| Bengaluru | 2 |
| Delhi | 3 |
| Hyderabad | 2 |
| Mumbai | 2 |

