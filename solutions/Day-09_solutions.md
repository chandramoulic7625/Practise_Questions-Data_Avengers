# Day-09 — Solutions

Questions: [../Practise_Questions/Day-09/questions.md](../Practise_Questions/Day-09/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Squares of Even Numbers

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def even_squares(nums):
    return [n * n for n in nums if n % 2 == 0]
```

**Verified output:**

```python
>>> even_squares([1, 2, 3, 4, 5, 6])
[4, 16, 36]
>>> even_squares([7, 9])
[]
```

---

### Q2. Customers Who Never Ordered

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct · **Practice link:** LeetCode 183 – Customers Who Never Order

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

### Q3. Sort Staff by Salary

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
def by_salary(staff):
    return [name for name, _ in sorted(staff, key=lambda t: t[1], reverse=True)]
```

**Verified output:**

```python
>>> by_salary([('Asha', 52000), ('Ben', 75000), ('Chirag', 61000)])
['Ben', 'Chirag', 'Asha']
```

---

### Q4. Dead Stock

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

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

### Q5. High-value Successful Transactions

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
def flagged_ids(txns):
    return [t["id"] for t in txns if t["amount"] > 1000 and t["status"] == "success"]
```

**Verified output:**

```python
>>> flagged_ids([{'id': 1, 'amount': 1500, 'status': 'success'}, {'id': 2, 'amount': 900, 'status': 'success'}, {'id': 3, 'amount': 2500, 'status': 'failed'}, {'id': 4, 'amount': 1001, 'status': 'success'}])
[1, 4]
```

---

### Q6. Order Count for Every Customer

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

---

### Q7. Transpose a Data Table

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
def transpose(rows):
    return [list(col) for col in zip(*rows)]
```

**Verified output:**

```python
>>> transpose([[1, 2, 3], [4, 5, 6]])
[[1, 4], [2, 5], [3, 6]]
>>> transpose([['id', 'name'], [1, 'Asha'], [2, 'Ben']])
[['id', 1, 2], ['name', 'Asha', 'Ben']]
```

