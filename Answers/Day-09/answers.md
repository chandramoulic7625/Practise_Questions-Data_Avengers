# Day-09 — Answers

Questions: [Practise_Questions/Day-09/questions.md](../../Practise_Questions/Day-09/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Squares of Even Numbers

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
nums_1 = [1, 2, 3, 4, 5, 6]
nums_2 = [7, 9]

def even_squares(nums):
    return [n * n for n in nums if n % 2 == 0]

print(even_squares(nums_1))
print(even_squares(nums_2))
```

**Verified output:**

```text
[4, 16, 36]
[]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Sort Staff by Salary

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
staff = [('Asha', 52000), ('Ben', 75000), ('Chirag', 61000)]

def by_salary(staff):
    return [name for name, _ in sorted(staff, key=lambda t: t[1], reverse=True)]

print(by_salary(staff))
```

**Verified output:**

```text
['Ben', 'Chirag', 'Asha']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · High-value Successful Transactions

**Level:** 🟠 Medium · **Type:** Situation-based

```python
# Input data
txns = [
    {'id': 1, 'amount': 1500, 'status': 'success'},
    {'id': 2, 'amount': 900, 'status': 'success'},
    {'id': 3, 'amount': 2500, 'status': 'failed'},
    {'id': 4, 'amount': 1001, 'status': 'success'},
]

def flagged_ids(txns):
    return [t["id"] for t in txns if t["amount"] > 1000 and t["status"] == "success"]

print(flagged_ids(txns))
```

**Verified output:**

```text
[1, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Transpose a Data Table

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
rows_1 = [[1, 2, 3], [4, 5, 6]]
rows_2 = [['id', 'name'], [1, 'Asha'], [2, 'Ben']]

def transpose(rows):
    return [list(col) for col in zip(*rows)]

print(transpose(rows_1))
print(transpose(rows_2))
```

**Verified output:**

```text
[[1, 4], [2, 5], [3, 6]]
[['id', 1, 2], ['name', 'Asha', 'Ben']]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Customers Who Never Ordered

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 183 – Customers Who Never Order · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT c.name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

**Output:**

| name |
|---|
| aditya verma |
| Pooja Reddy |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Dead Stock

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE oi.order_id IS NULL;
```

**Output:**

| product_id | product_name |
|---|---|
| 108 | Water Bottle |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Order Count for Every Customer

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT c.name, COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
```

**Output:**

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

> 💡 COUNT(*) would give 1 (not 0) for customers without orders, because the LEFT JOIN still produces one row for them.

