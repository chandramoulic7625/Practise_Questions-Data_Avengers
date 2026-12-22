# Day-07 — Answers

Questions: [Practise_Questions/Day-07/questions.md](../../Practise_Questions/Day-07/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Count Vowels

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
text_1 = 'Data Avengers Assemble'
text_2 = 'SQL'

def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")

print(count_vowels(text_1))
print(count_vowels(text_2))
```

**Verified output:**

```text
8
0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Celsius to Fahrenheit

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
temps = [0, 36.6, -40, 25]

def to_fahrenheit(temps):
    return [round(c * 9 / 5 + 32, 1) for c in temps]

print(to_fahrenheit(temps))
```

**Verified output:**

```text
[32.0, 97.9, -40.0, 77.0]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · GST Bill

**Level:** 🟠 Medium · **Type:** Data-based

```python
# Input data
prices = {'mug': 349, 'pen': 149}
cart = [('mug', 2), ('pen', 1), ('lamp', 3)]

def bill(prices, cart):
    subtotal = 0
    for product, qty in cart:
        if product in prices:
            subtotal += prices[product] * qty
    return round(subtotal * 1.18, 2)

print(bill(prices, cart))
```

**Verified output:**

```text
999.46
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Two Sum Budget

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 1 – Two Sum

```python
# Input data
prices_1 = [2, 7, 11, 15]
prices_2 = [3, 2, 4]
prices_3 = [3, 3]

def two_sum(prices, budget):
    seen = {}
    for i, p in enumerate(prices):
        if budget - p in seen:
            return [seen[budget - p], i]
        seen[p] = i

print(two_sum(prices_1, 9))
print(two_sum(prices_2, 6))
print(two_sum(prices_3, 6))
```

**Verified output:**

```text
[0, 1]
[1, 2]
[0, 1]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Discontinued Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Orders per Month

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Shared Cities

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

