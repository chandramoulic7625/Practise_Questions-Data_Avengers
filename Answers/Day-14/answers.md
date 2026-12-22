# Day-14 — Answers

Questions: [Practise_Questions/Day-14/questions.md](../../Practise_Questions/Day-14/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · All Positive?

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
values_1 = [3, 8, 1]
values_2 = [3, 0, 1]
values_3 = []

def all_positive(values):
    return all(v > 0 for v in values)

print(all_positive(values_1))
print(all_positive(values_2))
print(all_positive(values_3))
```

**Verified output:**

```text
True
False
True
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Price Lookup

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
products = ['mouse', 'hub', 'lamp']
prices = [799, 1599, 1299]

def price_lookup(products, prices):
    return dict(zip(products, prices))

print(price_lookup(products, prices))
```

**Verified output:**

```text
{'mouse': 799, 'hub': 1599, 'lamp': 1299}
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Majority Vote

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 169 – Majority Element

```python
# Input data
votes_1 = ['app', 'web', 'app', 'app', 'store']
votes_2 = [2, 2, 1, 1, 1, 2, 2]

def majority(votes):
    candidate, count = None, 0
    for v in votes:
        if count == 0:
            candidate = v
        count += 1 if v == candidate else -1
    return candidate

print(majority(votes_1))
print(majority(votes_2))
```

**Verified output:**

```text
app
2
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Merge Meeting Slots

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 56 – Merge Intervals

```python
# Input data
slots_1 = [[8, 10], [1, 3], [2, 6], [15, 18]]
slots_2 = [[1, 4], [4, 5]]

def merge_slots(slots):
    merged = []
    for start, end in sorted(slots):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

print(merge_slots(slots_1))
print(merge_slots(slots_2))
```

**Verified output:**

```text
[[1, 6], [8, 10], [15, 18]]
[[1, 5]]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Recent Hires

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Average Order Value by Channel

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Multi-category Buyers

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`products`](../../datasets/csv/AvengerMart_Products.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

