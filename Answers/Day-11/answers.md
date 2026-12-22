# Day-11 — Answers

Questions: [Practise_Questions/Day-11/questions.md](../../Practise_Questions/Day-11/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Count Data Rows

**Level:** 🟢 Easy · **Type:** Direct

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

print(count_rows('sales.csv'))
```

**Verified output:**

```text
4
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Active Users from JSON

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
json_text = '[{"name": "Asha", "active": true}, {"name": "Ben", "active": false}, {"name": "Chirag", "active": true}]'

import json

def active_names(json_text):
    users = json.loads(json_text)
    return [u["name"] for u in users if u["active"]]

print(active_names(json_text))
```

**Verified output:**

```text
['Asha', 'Chirag']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Revenue per Region from CSV

**Level:** 🟠 Medium · **Type:** Situation-based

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

print(revenue_by_region('sales.csv'))
```

**Verified output:**

```text
{'East': 1500, 'North': 1650, 'South': 1100}
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Robust CSV Total

**Level:** 🔴 Hard · **Type:** Tricky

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

print(robust_total('messy.csv'))
```

**Verified output:**

```text
(1599.5, 2)
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Inside Order 1005

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Biggest Delivered Orders

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Headcount for Every Department

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

