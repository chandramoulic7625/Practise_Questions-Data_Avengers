# Day-08 — Answers

Questions: [Practise_Questions/Day-08/questions.md](../../Practise_Questions/Day-08/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Final Price with Defaults

**Level:** 🟢 Easy · **Type:** Direct

```python
# No separate input data — the Test cell passes the values directly.

def final_price(price, discount=0, tax=0.18):
    after_discount = price * (1 - discount / 100)
    return round(after_discount * (1 + tax), 2)

print(final_price(1000))
print(final_price(1000, 10))
print(final_price(1000, discount=10, tax=0.05))
```

**Verified output:**

```text
1180.0
1062.0
945.0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Average Rating, Any Number of Inputs

**Level:** 🟠 Medium · **Type:** Indirect

```python
# No separate input data — the Test cell passes the values directly.

def average_rating(*ratings):
    if not ratings:
        return 0
    return round(sum(ratings) / len(ratings), 1)

print(average_rating(4, 5, 3))
print(average_rating(5))
print(average_rating())
```

**Verified output:**

```text
4.0
5.0
0
```

---

<a id="py-3"></a>

## 🐍 PY-3 · The Shared Shopping Cart Bug

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
item_1 = 'pen'
item_2 = 'book'
item_3 = 'mug'
cart = ['lamp']

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart

print(add_item(item_1))
print(add_item(item_2))
print(add_item(item_3, cart))
```

**Verified output:**

```text
['pen']
['book']
['lamp', 'mug']
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · June Orders with Names

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT o.order_id, c.name, o.order_date
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_date BETWEEN '2025-06-01' AND '2025-06-30'
ORDER BY o.order_id;
```

**Output:**

| order_id | name | order_date |
|---|---|---|
| 1017 | Vikram Rao | 2025-06-03 |
| 1018 | Neha Gupta | 2025-06-10 |
| 1019 | Meera Iyer | 2025-06-18 |
| 1020 | Kabir Khan | 2025-06-25 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Employees with Department

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT e.name, d.department_name
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
ORDER BY e.emp_id;
```

**Output:**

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

> 💡 Ayesha (no department) disappears — that is what INNER JOIN does.

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Revenue by Category

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
```

**Output:**

| category | revenue |
|---|---|
| Electronics | 25834 |
| Home | 10334 |
| Stationery | 5868 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Top Spender

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

```sql
SELECT c.name, SUM(oi.quantity * oi.unit_price) AS total_spent
FROM orders o
JOIN customers c   ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY c.customer_id, c.name
ORDER BY total_spent DESC
LIMIT 1;
```

**Output:**

| name | total_spent |
|---|---|
| Aarav Mehta | 7988 |

