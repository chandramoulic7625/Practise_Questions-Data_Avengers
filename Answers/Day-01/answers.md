# Day-01 — Answers

Questions: [Practise_Questions/Day-01/questions.md](../../Practise_Questions/Day-01/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Discount Tier

**Level:** 🟢 Easy · **Type:** Direct

```python
# Bill amounts at the Avenger Mart counter today
bill_amounts = [6000, 2345, 2000, 1294, 499, 5000]

def discount_percent(amount):
    if amount >= 5000:
        return 20
    elif amount >= 2000:
        return 10
    elif amount >= 500:
        return 5
    return 0

for amount in bill_amounts:
    print(amount, "->", discount_percent(amount), "% discount")
```

**Verified output:**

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

```python
# Today's deliveries: (order_value, distance_km, is_member)
deliveries = [
    (300, 3, False),
    (600, 8, False),
    (200, 10, True),
    (499, 5, False),
    (450, 12, False),
]

def delivery_fee(order_value, distance_km, is_member):
    if is_member:
        return 0
    base = 0 if order_value >= 499 else 40
    surcharge = 5 * (distance_km - 5) if distance_km > 5 else 0
    return base + surcharge

for order_value, distance_km, is_member in deliveries:
    fee = delivery_fee(order_value, distance_km, is_member)
    print(f"value={order_value}, km={distance_km}, member={is_member} -> fee {fee}")
```

**Verified output:**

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

```python
# Billing months as 'YYYY-MM' strings
months = ["2024-02", "1900-02", "2000-02", "2025-04", "2025-01"]

def days_in_month(year, month):
    if month == 2:
        leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        return 29 if leap else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31

for ym in months:
    year, month = int(ym[:4]), int(ym[5:])
    print(ym, "->", days_in_month(year, month), "days")
```

**Verified output:**

```text
2024-02 -> 29 days
1900-02 -> 28 days
2000-02 -> 29 days
2025-04 -> 30 days
2025-01 -> 31 days
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Electronics Catalogue

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** Similar to LeetCode 1757 – Recyclable and Low Fat Products · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Delhi Sign-ups

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Orders Needing Follow-up

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Not Referred by Customer 1

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 584 – Find Customer Referee · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

