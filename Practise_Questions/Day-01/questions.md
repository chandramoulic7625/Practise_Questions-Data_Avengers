# Day-01 — Warm-up: Conditions & Basic SELECT

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Variables, operators, if-elif-else | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | SELECT, WHERE, NULL comparisons | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Discount Tier](#py-1) — Easy · Direct
- 🐍 [PY-2 · Delivery Fee Calculator](#py-2) — Medium · Situation-based
- 🐍 [PY-3 · Days in a Month](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · Electronics Catalogue](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Delhi Sign-ups](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Orders Needing Follow-up](#sql-3) — Medium · Indirect
- 🗄️ [SQL-4 · Not Referred by Customer 1](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Discount Tier

**Level:** 🟢 Easy · **Type:** Direct

Avenger Mart gives a discount based on the bill amount:

| Bill amount | Discount |
|---|---|
| 5000 or more | 20% |
| 2000 – 4999 | 10% |
| 500 – 1999 | 5% |
| below 500 | 0% |

Write a function `discount_percent(amount)` that returns the discount percentage as an integer.

**Input** — run this first:

```python
# Bill amounts at the Avenger Mart counter today
bill_amounts = [6000, 2345, 2000, 1294, 499, 5000]
```

**Test** — run this after writing your function:

```python
for amount in bill_amounts:
    print(amount, "->", discount_percent(amount), "% discount")
```

**Expected output:**

```text
6000 -> 20 % discount
2345 -> 10 % discount
2000 -> 10 % discount
1294 -> 5 % discount
499 -> 0 % discount
5000 -> 20 % discount
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Delivery Fee Calculator

**Level:** 🟠 Medium · **Type:** Situation-based

Delivery fee rules at Avenger Mart:

1. Members (`is_member=True`) never pay any delivery fee.
2. Otherwise the base fee is ₹40, but it is **waived** when `order_value >= 499`.
3. Non-members also pay a distance surcharge of ₹5 for **every km beyond 5 km** — even when the base fee is waived.

Write `delivery_fee(order_value, distance_km, is_member)` that returns the total fee.

**Input** — run this first:

```python
# Today's deliveries: (order_value, distance_km, is_member)
deliveries = [
    (300, 3, False),
    (600, 8, False),
    (200, 10, True),
    (499, 5, False),
    (450, 12, False),
]
```

**Test** — run this after writing your function:

```python
for order_value, distance_km, is_member in deliveries:
    fee = delivery_fee(order_value, distance_km, is_member)
    print(f"value={order_value}, km={distance_km}, member={is_member} -> fee {fee}")
```

**Expected output:**

```text
value=300, km=3, member=False -> fee 40
value=600, km=8, member=False -> fee 15
value=200, km=10, member=True -> fee 0
value=499, km=5, member=False -> fee 0
value=450, km=12, member=False -> fee 75
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Days in a Month

**Level:** 🔴 Hard · **Type:** Tricky

Write `days_in_month(year, month)` that returns how many days the given month has.

Leap-year rule: a year is a leap year if it is divisible by 4, **except** century years (divisible by 100),
which are leap years only if they are also divisible by 400.

**Input** — run this first:

```python
# Billing months as 'YYYY-MM' strings
months = ["2024-02", "1900-02", "2000-02", "2025-04", "2025-01"]
```

**Test** — run this after writing your function:

```python
for ym in months:
    year, month = int(ym[:4]), int(ym[5:])
    print(ym, "->", days_in_month(year, month), "days")
```

**Expected output:**

```text
2024-02 -> 29 days
1900-02 -> 28 days
2000-02 -> 29 days
2025-04 -> 30 days
2025-01 -> 31 days
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Electronics Catalogue

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** Similar to LeetCode 1757 – Recyclable and Low Fat Products · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Write a query to list the `product_name` and `price` of every product in the **Electronics** category, cheapest first.

**Expected output:**

| product_name | price |
|---|---|
| Wireless Mouse | 799 |
| USB-C Hub | 1599 |
| Laptop Stand | 1899 |
| Mechanical Keyboard | 2499 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Delhi Sign-ups

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

The Delhi city team wants to call every customer from **Delhi**.
Return the `name` and `signup_date` of these customers, ordered by `signup_date`.

**Expected output:**

| name | signup_date |
|---|---|
| Diya Sharma | 2025-01-12 |
| Sara Ali | 2025-04-02 |
| Neha Gupta | 2025-05-05 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Orders Needing Follow-up

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Not Referred by Customer 1

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 584 – Find Customer Referee · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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


---

✅ Done? Check your work in [Answers/Day-01/answers.md](../../Answers/Day-01/answers.md)

