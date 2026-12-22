# Day-04 — Answers

Questions: [Practise_Questions/Day-04/questions.md](../../Practise_Questions/Day-04/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Remove Duplicates, Keep Order

**Level:** 🟢 Easy · **Type:** Direct

```python
# City of the customer behind each of the first 12 orders (orders + customers tables)
order_cities = ["Mumbai", "Delhi", "Mumbai", "Bengaluru", "Mumbai", "Delhi",
                "Kolkata", "Mumbai", "Chennai", "Mumbai", "Bengaluru", "Delhi"]

# Search terms typed by users (case differs)
search_terms = ["pen", "Pen", "pen"]

def dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

print(dedupe(order_cities))
print(dedupe(search_terms))
```

**Verified output:**

```text
['Mumbai', 'Delhi', 'Bengaluru', 'Kolkata', 'Chennai']
['pen', 'Pen']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Second Largest Order Value

**Level:** 🟢 Easy · **Type:** Data-based

```python
# Bill value of orders 1001-1008 (quantity x unit_price, from order_items)
order_values = [2345, 2499, 1997, 1899, 2195, 698, 1294, 2399]

# A day where both orders had the same value
same_values = [300, 300]

def second_largest(values):
    unique = sorted(set(values), reverse=True)
    return unique[1] if len(unique) > 1 else None

print(second_largest(order_values))
print(second_largest(same_values))
```

**Verified output:**

```text
2399
None
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Push Failed Readings to the End

**Level:** 🟠 Medium · **Type:** Situation-based · **Practice link:** LeetCode 283 – Move Zeroes

```python
# Temperature sensor readings (0 = failed reading)
readings = [0, 5, 0, 3, 12]
all_failed = [0, 0]

def move_zeros(readings):
    non_zero = [r for r in readings if r != 0]
    return non_zero + [0] * (len(readings) - len(non_zero))

print(move_zeros(readings))
print(move_zeros(all_failed))
print(readings)   # the original list must not change
```

**Verified output:**

```text
[5, 3, 12, 0, 0]
[0, 0]
[0, 5, 0, 3, 12]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Rotate the Week

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 189 – Rotate Array

```python
# Weekly staff rota and two small edge cases
week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
pair = [1, 2]
single = [9]

def rotate(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]

print(rotate(week, 3))
print(rotate(pair, 5))
print(rotate(single, 0))
```

**Verified output:**

```text
['Fri', 'Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu']
[2, 1]
[9]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Missing Salaries

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT name
FROM employees
WHERE salary IS NULL;
```

**Output:**

| name |
|---|
| Deepak Jain |

> 💡 `salary = NULL` never matches anything — always use `IS NULL`.

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Contact Sheet

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
SELECT name, COALESCE(email, 'not provided') AS email_to_use
FROM customers
ORDER BY customer_id;
```

**Output:**

| name | email_to_use |
|---|---|
| Aarav Mehta | aarav@gmail.com |
| Diya Sharma | diya.sharma@yahoo.com |
| Kabir Khan | not provided |
| Isha Patel | isha@gmail.com |
| Rohan Das | rohan.das@outlook.com |
| Meera Iyer | meera@gmail.com |
| Arjun Nair | arjun.nair@gmail |
| Sara Ali | sara@yahoo.com |
| Vikram Rao | not provided |
| Neha Gupta | neha.gupta@gmail.com |
| aditya verma | ADITYA@GMAIL.COM |
| Pooja Reddy | pooja@gmail.com |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Three Ways to Count

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

```sql
SELECT COUNT(*)               AS total_rows,
       COUNT(salary)          AS salaries_recorded,
       COUNT(DISTINCT salary) AS distinct_salaries
FROM employees;
```

**Output:**

| total_rows | salaries_recorded | distinct_salaries |
|---|---|---|
| 13 | 12 | 11 |

> 💡 COUNT(*) counts rows, COUNT(col) skips NULLs, COUNT(DISTINCT col) also removes repeats.

