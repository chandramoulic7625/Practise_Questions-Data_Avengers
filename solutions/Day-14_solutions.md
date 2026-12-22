# Day-14 — Solutions

Questions: [../Practise_Questions/Day-14/questions.md](../Practise_Questions/Day-14/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. All Positive?

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def all_positive(values):
    return all(v > 0 for v in values)
```

**Verified output:**

```python
>>> all_positive([3, 8, 1])
True
>>> all_positive([3, 0, 1])
False
>>> all_positive([])
True
```

---

### Q2. Recent Hires

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT e.name, d.department_name, e.hire_date
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE e.hire_date >= '2022-01-01'
ORDER BY e.hire_date;
```

**Output:**

| name | department_name | hire_date |
|---|---|---|
| Sneha Kulkarni | Analytics | 2022-01-10 |
| Nikita Bose | Marketing | 2022-08-16 |
| Lakshmi Rao | Engineering | 2023-02-01 |
| Ritu Singh | Sales | 2023-05-05 |
| Deepak Jain | Sales | 2024-03-11 |

---

### Q3. Price Lookup

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
def price_lookup(products, prices):
    return dict(zip(products, prices))
```

**Verified output:**

```python
>>> price_lookup(['mouse', 'hub', 'lamp'], [799, 1599, 1299])
{'mouse': 799, 'hub': 1599, 'lamp': 1299}
```

---

### Q4. Average Order Value by Channel

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT o.channel,
       COUNT(*) AS orders,
       ROUND(AVG(t.order_total), 2) AS avg_order_value
FROM orders o
JOIN (SELECT order_id, SUM(quantity * unit_price) AS order_total
      FROM order_items GROUP BY order_id) t ON o.order_id = t.order_id
WHERE o.status = 'delivered'
GROUP BY o.channel
ORDER BY o.channel;
```

**Output:**

| channel | orders | avg_order_value |
|---|---|---|
| app | 10 | 2175.2 |
| web | 5 | 2438.2 |

> 💡 Total each order first; averaging line items directly would give the average line value, not the average order value.

---

### Q5. Majority Vote

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 169 – Majority Element

```python
def majority(votes):
    candidate, count = None, 0
    for v in votes:
        if count == 0:
            candidate = v
        count += 1 if v == candidate else -1
    return candidate
```

**Verified output:**

```python
>>> majority(['app', 'web', 'app', 'app', 'store'])
'app'
>>> majority([2, 2, 1, 1, 1, 2, 2])
2
```

---

### Q6. Merge Meeting Slots

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 56 – Merge Intervals

```python
def merge_slots(slots):
    merged = []
    for start, end in sorted(slots):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

**Verified output:**

```python
>>> merge_slots([[8, 10], [1, 3], [2, 6], [15, 18]])
[[1, 6], [8, 10], [15, 18]]
>>> merge_slots([[1, 4], [4, 5]])
[[1, 5]]
```

---

### Q7. Multi-category Buyers

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
SELECT c.name, COUNT(DISTINCT p.category) AS categories
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
GROUP BY c.customer_id, c.name
HAVING COUNT(DISTINCT p.category) >= 2
ORDER BY categories DESC, c.name;
```

**Output:**

| name | categories |
|---|---|
| Aarav Mehta | 3 |
| Isha Patel | 3 |
| Neha Gupta | 3 |
| Rohan Das | 3 |
| Diya Sharma | 2 |
| Kabir Khan | 2 |
| Meera Iyer | 2 |

