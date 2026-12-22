# Day-10 — Answers

Questions: [Practise_Questions/Day-10/questions.md](../../Practise_Questions/Day-10/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Safe Divide

**Level:** 🟢 Easy · **Type:** Direct

```python
# No separate input data — the Test cell passes the values directly.

def safe_divide(a, b):
    try:
        return round(a / b, 2)
    except ZeroDivisionError:
        return None

print(safe_divide(10, 4))
print(safe_divide(5, 0))
```

**Verified output:**

```text
2.5
None
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Clean Integer List

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Input data
values = ['10', 'x', '3.5', '7', ' 8 ']

def to_ints(values):
    out = []
    for v in values:
        try:
            out.append(int(v))
        except ValueError:
            pass
    return out

print(to_ints(values))
```

**Verified output:**

```text
[10, 7, 8]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Config Parser

**Level:** 🟠 Medium · **Type:** Indirect

```python
# Input data
lines = ['host = db.local', 'port=5432', '', 'debug', 'a=b=c', '=oops']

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

print(parse_config(lines))
```

**Verified output:**

```text
({'host': 'db.local', 'port': '5432'}, [4, 5, 6])
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Order Validator

**Level:** 🔴 Hard · **Type:** Tricky

```python
# Input data
order_1 = {'qty': 2, 'price': 99.5}
order_2 = {'price': 10}
order_3 = {'qty': 0, 'price': 10}
order_4 = {'qty': 1, 'price': '10'}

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

print(check(order_1))
print(check(order_2))
print(check(order_3))
print(check(order_4))
```

**Verified output:**

```text
OK
KeyError: missing qty
ValueError: qty must be positive
TypeError: price must be a number
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Who Reports to Whom

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Earning More Than the Boss

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** LeetCode 181 – Employees Earning More Than Their Managers · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Managers with 2+ Direct Reports

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 570 – Managers with at Least 5 Direct Reports · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

