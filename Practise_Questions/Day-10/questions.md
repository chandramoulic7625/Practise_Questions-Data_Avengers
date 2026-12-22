# Day-10 — Error Handling & SELF JOIN

**Python topic:** try / except, catching specific errors, raising errors  
**SQL topic:** SELF JOIN  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Safe Divide | Easy | Python | Direct |
| Q2 | Who Reports to Whom | Easy | SQL | Direct |
| Q3 | Clean Integer List | Easy | Python | Data-based |
| Q4 | Earning More Than the Boss | Medium | SQL | Situation-based |
| Q5 | Config Parser | Medium | Python | Indirect |
| Q6 | Managers with 2+ Direct Reports | Hard | SQL | Tricky |
| Q7 | Order Validator | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Safe Divide

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `safe_divide(a, b)` that returns `a / b` rounded to 2 decimals, or `None` when `b` is zero.
Use `try/except` instead of an `if`.

**Examples:**

```python
>>> safe_divide(10, 4)
2.5
>>> safe_divide(5, 0)
None
```

---

### Q2. Who Reports to Whom

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return each employee's `name` as `employee` and their manager's name as `manager`, for employees who have a manager.
Order by the employee's `emp_id`.

**Expected output:**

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

A CSV column was read as text. Write `to_ints(values)` that converts each value to an `int`, skipping values that
cannot be converted (like `'x'` or `'3.5'`).

**Examples:**

```python
>>> to_ints(['10', 'x', '3.5', '7', ' 8 '])
[10, 7, 8]
```

---

### Q4. Earning More Than the Boss

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** LeetCode 181 – Employees Earning More Than Their Managers

HR suspects some employees earn more than their own manager. Return the `name` of those employees.

**Expected output:**

| name |
|---|
| Farhan Sheikh |

---

### Q5. Config Parser

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

A config file has lines like `key=value`. Write `parse_config(lines)` that returns a tuple `(config, bad_lines)`:
- `config` — dict of valid key/value pairs (strip spaces)
- `bad_lines` — list of **1-based line numbers** that are not in `key=value` form (blank lines are ignored, not bad)

**Examples:**

```python
>>> parse_config(['host = db.local', 'port=5432', '', 'debug', 'a=b=c', '=oops'])
({'host': 'db.local', 'port': '5432'}, [4, 5, 6])
```

---

### Q6. Managers with 2+ Direct Reports

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 570 – Managers with at Least 5 Direct Reports

Return the `name` of every manager who has **at least 2 direct reports**, ordered by name.

**Expected output:**

| name |
|---|
| Anita Desai |
| Karan Malhotra |
| Manish Yadav |

---

### Q7. Order Validator

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `validate_order(order)` that **raises** errors for a bad order dictionary:
- `KeyError("missing qty")` if `qty` is missing
- `ValueError("qty must be positive")` if `qty <= 0`
- `TypeError("price must be a number")` if `price` is not an `int` or `float`

Then write `check(order)` that calls it and returns `'OK'` or `'<ErrorName>: <message>'`.

**Examples:**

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

