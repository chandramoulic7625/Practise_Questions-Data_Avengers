# Day-07 — Week 1 Revision

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Mixed: strings, lists, dicts, conditions | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Mixed: filters, aggregates, GROUP BY | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Count Vowels](#py-1) — Easy · Direct
- 🐍 [PY-2 · Celsius to Fahrenheit](#py-2) — Easy · Data-based
- 🐍 [PY-3 · GST Bill](#py-3) — Medium · Data-based
- 🐍 [PY-4 · Two Sum Budget](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Discontinued Products](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Orders per Month](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Shared Cities](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Count Vowels

**Level:** 🟢 Easy · **Type:** Direct

Write `count_vowels(text)` that returns how many vowels (a, e, i, o, u — any case) are in the text.

**Input** — run this first:

```python
# Input data
text_1 = 'Data Avengers Assemble'
text_2 = 'SQL'
```

**Test** — run this after writing your function:

```python
print(count_vowels(text_1))
print(count_vowels(text_2))
```

**Expected output:**

```text
8
0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Celsius to Fahrenheit

**Level:** 🟢 Easy · **Type:** Data-based

Write `to_fahrenheit(temps)` that converts a list of Celsius temperatures to Fahrenheit (F = C × 9/5 + 32),
rounded to 1 decimal.

**Input** — run this first:

```python
# Input data
temps = [0, 36.6, -40, 25]
```

**Test** — run this after writing your function:

```python
print(to_fahrenheit(temps))
```

**Expected output:**

```text
[32.0, 97.9, -40.0, 77.0]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · GST Bill

**Level:** 🟠 Medium · **Type:** Data-based

Write `bill(prices, cart)` where `prices` is `{product: unit_price}` and `cart` is a list of `(product, qty)`.
Return the total bill **including 18% GST**, rounded to 2 decimals. Skip products that are not in `prices`.

**Input** — run this first:

```python
# Input data
prices = {'mug': 349, 'pen': 149}
cart = [('mug', 2), ('pen', 1), ('lamp', 3)]
```

**Test** — run this after writing your function:

```python
print(bill(prices, cart))
```

**Expected output:**

```text
999.46
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Two Sum Budget

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 1 – Two Sum

Given a list of product prices and a `budget`, return the **indices** of the two products whose prices add up
exactly to the budget. Exactly one answer exists; you may not use the same product twice. Aim for one pass with a dictionary.

**Input** — run this first:

```python
# Input data
prices_1 = [2, 7, 11, 15]
prices_2 = [3, 2, 4]
prices_3 = [3, 3]
```

**Test** — run this after writing your function:

```python
print(two_sum(prices_1, 9))
print(two_sum(prices_2, 6))
print(two_sum(prices_3, 6))
```

**Expected output:**

```text
[0, 1]
[1, 2]
[0, 1]
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Discontinued Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return the `product_name` of every product that is **no longer active**.

**Expected output:**

| product_name |
|---|
| Water Bottle |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Orders per Month

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Shared Cities

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

Return the cities that have **more than one** customer, with the count as `customers`.
Remove leading/trailing spaces from city names before grouping. Order by city.

**Expected output:**

| city | customers |
|---|---|
| Bengaluru | 2 |
| Delhi | 3 |
| Hyderabad | 2 |
| Mumbai | 2 |


---

✅ Done? Check your work in [Answers/Day-07/answers.md](../../Answers/Day-07/answers.md)

