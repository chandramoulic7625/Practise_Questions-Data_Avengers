# Day-10 — Error Handling & SELF JOIN

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | try / except, catching specific errors, raising errors | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | SELF JOIN | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Safe Divide](#py-1) — Easy · Direct
- 🐍 [PY-2 · Clean Integer List](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Config Parser](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Order Validator](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Who Reports to Whom](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Earning More Than the Boss](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Managers with 2+ Direct Reports](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Safe Divide

**Level:** 🟢 Easy · **Type:** Direct

Write `safe_divide(a, b)` that returns `a / b` rounded to 2 decimals, or `None` when `b` is zero.
Use `try/except` instead of an `if`.

**Input** — run this first:

```python
# No separate input data — the Test cell passes the values directly.
```

**Test** — run this after writing your function:

```python
print(safe_divide(10, 4))
print(safe_divide(5, 0))
```

**Expected output:**

```text
2.5
None
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Clean Integer List

**Level:** 🟢 Easy · **Type:** Data-based

A CSV column was read as text. Write `to_ints(values)` that converts each value to an `int`, skipping values that
cannot be converted (like `'x'` or `'3.5'`).

**Input** — run this first:

```python
# Input data
values = ['10', 'x', '3.5', '7', ' 8 ']
```

**Test** — run this after writing your function:

```python
print(to_ints(values))
```

**Expected output:**

```text
[10, 7, 8]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Config Parser

**Level:** 🟠 Medium · **Type:** Indirect

A config file has lines like `key=value`. Write `parse_config(lines)` that returns a tuple `(config, bad_lines)`:
- `config` — dict of valid key/value pairs (strip spaces)
- `bad_lines` — list of **1-based line numbers** that are not in `key=value` form (blank lines are ignored, not bad)

**Input** — run this first:

```python
# Input data
lines = ['host = db.local', 'port=5432', '', 'debug', 'a=b=c', '=oops']
```

**Test** — run this after writing your function:

```python
print(parse_config(lines))
```

**Expected output:**

```text
({'host': 'db.local', 'port': '5432'}, [4, 5, 6])
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Order Validator

**Level:** 🔴 Hard · **Type:** Tricky

Write `validate_order(order)` that **raises** errors for a bad order dictionary:
- `KeyError("missing qty")` if `qty` is missing
- `ValueError("qty must be positive")` if `qty <= 0`
- `TypeError("price must be a number")` if `price` is not an `int` or `float`

Then write `check(order)` that calls it and returns `'OK'` or `'<ErrorName>: <message>'`.

**Input** — run this first:

```python
# Input data
order_1 = {'qty': 2, 'price': 99.5}
order_2 = {'price': 10}
order_3 = {'qty': 0, 'price': 10}
order_4 = {'qty': 1, 'price': '10'}
```

**Test** — run this after writing your function:

```python
print(check(order_1))
print(check(order_2))
print(check(order_3))
print(check(order_4))
```

**Expected output:**

```text
OK
KeyError: missing qty
ValueError: qty must be positive
TypeError: price must be a number
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Who Reports to Whom

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Earning More Than the Boss

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** LeetCode 181 – Employees Earning More Than Their Managers · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

HR suspects some employees earn more than their own manager. Return the `name` of those employees.

**Expected output:**

| name |
|---|
| Farhan Sheikh |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Managers with 2+ Direct Reports

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 570 – Managers with at Least 5 Direct Reports · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

Return the `name` of every manager who has **at least 2 direct reports**, ordered by name.

**Expected output:**

| name |
|---|
| Anita Desai |
| Karan Malhotra |
| Manish Yadav |


---

✅ Done? Check your work in [Answers/Day-10/answers.md](../../Answers/Day-10/answers.md)

