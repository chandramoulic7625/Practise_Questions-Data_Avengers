# Day-15 — Solutions

Questions: [../Practise_Questions/Day-15/questions.md](../Practise_Questions/Day-15/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Array Shape and Mean

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import numpy as np

def summary(temps):
    arr = np.array(temps)
    return arr.shape, round(float(arr.mean()), 2)
```

**Verified output:**

```python
>>> summary([31.5, 33.0, 29.8, 35.2])
((4,), 32.38)
```

---

### Q2. Above-average Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Students Above 75

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import numpy as np

def above(scores, cutoff):
    arr = np.array(scores)
    return arr[arr > cutoff]
```

**Verified output:**

```python
>>> above([88, 72, 95, 60, 76], 75)
array([88, 95, 76])
```

---

### Q4. Customers with a Cancellation

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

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

### Q5. Min–Max Scaling

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
import numpy as np

def min_max_scale(values):
    arr = np.array(values, dtype=float)
    return np.round((arr - arr.min()) / (arr.max() - arr.min()), 2)
```

**Verified output:**

```python
>>> min_max_scale([799, 2499, 1599, 249, 149])
array([0.28, 1.  , 0.62, 0.04, 0.  ])
```

---

### Q6. Top Earner per Department

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 184 – Department Highest Salary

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

---

### Q7. Copy, Not View

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import numpy as np

def clip_negatives(arr):
    new = arr.copy()
    new[new < 0] = 0
    return new, arr
```

**Verified output:**

```python
>>> clip_negatives(np.array([5, -2, 7, -9, 0]))
(array([5, 0, 7, 0, 0]), array([ 5, -2,  7, -9,  0]))
```

