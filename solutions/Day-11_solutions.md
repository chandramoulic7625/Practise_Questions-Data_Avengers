# Day-11 — Solutions

Questions: [../Practise_Questions/Day-11/questions.md](../Practise_Questions/Day-11/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Count Data Rows

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
# creates the sample file used by the examples
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n')

import csv

def count_rows(path):
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader)
        return sum(1 for _ in reader)
```

**Verified output:**

```python
>>> count_rows('sales.csv')
4
```

---

### Q2. Inside Order 1005

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT p.product_name, oi.quantity
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
WHERE oi.order_id = 1005;
```

**Output:**

| product_name | quantity |
|---|---|
| USB-C Hub | 1 |
| Gel Pen Set | 4 |

---

### Q3. Active Users from JSON

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import json

def active_names(json_text):
    users = json.loads(json_text)
    return [u["name"] for u in users if u["active"]]
```

**Verified output:**

```python
>>> active_names('[{"name": "Asha", "active": true}, {"name": "Ben", "active": false}, {"name": "Chirag", "active": true}]')
['Asha', 'Chirag']
```

---

### Q4. Biggest Delivered Orders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT o.order_id, c.name, SUM(oi.quantity * oi.unit_price) AS order_total
FROM orders o
JOIN customers c    ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY o.order_id, c.name
ORDER BY order_total DESC
LIMIT 5;
```

**Output:**

| order_id | name | order_total |
|---|---|---|
| 1020 | Kabir Khan | 3798 |
| 1013 | Diya Sharma | 3198 |
| 1014 | Neha Gupta | 2796 |
| 1009 | Meera Iyer | 2788 |
| 1011 | Arjun Nair | 2698 |

---

### Q5. Revenue per Region from CSV

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n5,South,300\n')

import csv

def revenue_by_region(path):
    totals = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            totals[row["region"]] = totals.get(row["region"], 0) + int(row["amount"])
    return dict(sorted(totals.items()))
```

**Verified output:**

```python
>>> revenue_by_region('sales.csv')
{'East': 1500, 'North': 1650, 'South': 1100}
```

---

### Q6. Robust CSV Total

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
with open('messy.csv', 'w') as f:
    f.write('order_id,amount\n1,1200\n\n2,abc\n3,\n4,99.5\n5,300\n')

import csv

def robust_total(path):
    total, skipped = 0.0, 0
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if not any((v or "").strip() for v in row.values()):
                continue
            try:
                total += float(row["amount"])
            except (TypeError, ValueError):
                skipped += 1
    return round(total, 2), skipped
```

**Verified output:**

```python
>>> robust_total('messy.csv')
(1599.5, 2)
```

---

### Q7. Headcount for Every Department

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
SELECT d.department_name, COUNT(e.emp_id) AS headcount
FROM departments d
LEFT JOIN employees e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY headcount DESC, d.department_name;
```

**Output:**

| department_name | headcount |
|---|---|
| Engineering | 4 |
| Analytics | 3 |
| Sales | 3 |
| Marketing | 2 |
| Finance | 0 |

