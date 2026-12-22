# Day-15 — Answers

Questions: [Practise_Questions/Day-15/questions.md](../../Practise_Questions/Day-15/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Array Shape and Mean

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
temps = [31.5, 33.0, 29.8, 35.2]

import numpy as np

def summary(temps):
    arr = np.array(temps)
    return arr.shape, round(float(arr.mean()), 2)

print(summary(temps))
```

**Verified output:**

```text
((4,), 32.38)
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Students Above 75

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
scores = [88, 72, 95, 60, 76]

import numpy as np

def above(scores, cutoff):
    arr = np.array(scores)
    return arr[arr > cutoff]

print(above(scores, 75))
```

**Verified output:**

```text
[88 95 76]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Min–Max Scaling

**Level:** 🟠 Medium · **Type:** Situation-based

```python
# Input data
values = [799, 2499, 1599, 249, 149]

import numpy as np

def min_max_scale(values):
    arr = np.array(values, dtype=float)
    return np.round((arr - arr.min()) / (arr.max() - arr.min()), 2)

print(min_max_scale(values))
```

**Verified output:**

```text
[0.28 1.   0.62 0.04 0.  ]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Copy, Not View

**Level:** 🔴 Hard · **Type:** Tricky

```python
import numpy as np

# Input data
arr = np.array([5, -2, 7, -9, 0])

import numpy as np

def clip_negatives(arr):
    new = arr.copy()
    new[new < 0] = 0
    return new, arr

print(clip_negatives(arr))
```

**Verified output:**

```text
(array([5, 0, 7, 0, 0]), array([ 5, -2,  7, -9,  0]))
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Above-average Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

```sql
SELECT product_name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
```

**Output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |
| Desk Lamp | 1299 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Customers with a Cancellation

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT name
FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'cancelled')
ORDER BY name;
```

**Output:**

| name |
|---|
| Kabir Khan |
| Rohan Das |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Top Earner per Department

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 184 – Department Highest Salary · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT d.department_name, e.name, e.salary
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE e.salary = (SELECT MAX(salary) FROM employees e2
                  WHERE e2.department_id = e.department_id)
ORDER BY d.department_name;
```

**Output:**

| department_name | name | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Engineering | Farhan Sheikh | 165000 |
| Marketing | Tarun Joshi | 110000 |
| Sales | Manish Yadav | 105000 |

