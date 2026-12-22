# Day-08 — Solutions

Questions: [../Practise_Questions/Day-08/questions.md](../Practise_Questions/Day-08/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Final Price with Defaults

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def final_price(price, discount=0, tax=0.18):
    after_discount = price * (1 - discount / 100)
    return round(after_discount * (1 + tax), 2)
```

**Verified output:**

```python
>>> final_price(1000)
1180.0
>>> final_price(1000, 10)
1062.0
>>> final_price(1000, discount=10, tax=0.05)
945.0
```

---

### Q2. June Orders with Names

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Employees with Department

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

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

### Q4. Average Rating, Any Number of Inputs

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
def average_rating(*ratings):
    if not ratings:
        return 0
    return round(sum(ratings) / len(ratings), 1)
```

**Verified output:**

```python
>>> average_rating(4, 5, 3)
4.0
>>> average_rating(5)
5.0
>>> average_rating()
0
```

---

### Q5. Revenue by Category

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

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

### Q6. The Shared Shopping Cart Bug

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
```

**Verified output:**

```python
>>> add_item('pen')
['pen']
>>> add_item('book')
['book']
>>> add_item('mug', ['lamp'])
['lamp', 'mug']
```

---

### Q7. Top Spender

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

