# Day-10 — Solutions

Questions: [../Practise_Questions/Day-10/questions.md](../Practise_Questions/Day-10/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Safe Divide

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def safe_divide(a, b):
    try:
        return round(a / b, 2)
    except ZeroDivisionError:
        return None
```

**Verified output:**

```python
>>> safe_divide(10, 4)
2.5
>>> safe_divide(5, 0)
None
```

---

### Q2. Who Reports to Whom

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
ORDER BY e.emp_id;
```

**Output:**

| employee | manager |
|---|---|
| Rahul Verma | Anita Desai |
| Sneha Kulkarni | Anita Desai |
| Priya Menon | Karan Malhotra |
| Farhan Sheikh | Karan Malhotra |
| Lakshmi Rao | Priya Menon |
| Nikita Bose | Tarun Joshi |
| Ritu Singh | Manish Yadav |
| Deepak Jain | Manish Yadav |
| Ayesha Siddiqui | Anita Desai |

---

### Q3. Clean Integer List

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
def to_ints(values):
    out = []
    for v in values:
        try:
            out.append(int(v))
        except ValueError:
            pass
    return out
```

**Verified output:**

```python
>>> to_ints(['10', 'x', '3.5', '7', ' 8 '])
[10, 7, 8]
```

---

### Q4. Earning More Than the Boss

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** LeetCode 181 – Employees Earning More Than Their Managers

```sql
SELECT e.name
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
```

**Output:**

| name |
|---|
| Farhan Sheikh |

---

### Q5. Config Parser

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

```python
def parse_config(lines):
    config, bad = {}, []
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            key, value = line.split("=")
            if not key.strip():
                raise ValueError
            config[key.strip()] = value.strip()
        except ValueError:
            bad.append(i)
    return config, bad
```

**Verified output:**

```python
>>> parse_config(['host = db.local', 'port=5432', '', 'debug', 'a=b=c', '=oops'])
({'host': 'db.local', 'port': '5432'}, [4, 5, 6])
```

---

### Q6. Managers with 2+ Direct Reports

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 570 – Managers with at Least 5 Direct Reports

```sql
SELECT m.name
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
GROUP BY m.emp_id, m.name
HAVING COUNT(*) >= 2
ORDER BY m.name;
```

**Output:**

| name |
|---|
| Anita Desai |
| Karan Malhotra |
| Manish Yadav |

---

### Q7. Order Validator

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
def validate_order(order):
    if "qty" not in order:
        raise KeyError("missing qty")
    if order["qty"] <= 0:
        raise ValueError("qty must be positive")
    if not isinstance(order.get("price"), (int, float)):
        raise TypeError("price must be a number")

def check(order):
    try:
        validate_order(order)
        return "OK"
    except (KeyError, ValueError, TypeError) as e:
        msg = e.args[0]
        return f"{type(e).__name__}: {msg}"
```

**Verified output:**

```python
>>> check({'qty': 2, 'price': 99.5})
'OK'
>>> check({'price': 10})
'KeyError: missing qty'
>>> check({'qty': 0, 'price': 10})
'ValueError: qty must be positive'
>>> check({'qty': 1, 'price': '10'})
'TypeError: price must be a number'
```

