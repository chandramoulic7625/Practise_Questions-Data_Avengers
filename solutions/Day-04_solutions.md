# Day-04 — Solutions

Questions: [../Practise_Questions/Day-04/questions.md](../Practise_Questions/Day-04/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Remove Duplicates, Keep Order

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
```

**Verified output:**

```python
>>> dedupe([3, 1, 3, 2, 1])
[3, 1, 2]
>>> dedupe(['pen', 'Pen', 'pen'])
['pen', 'Pen']
```

---

### Q2. Missing Salaries

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Second Largest Order Value

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
def second_largest(values):
    unique = sorted(set(values), reverse=True)
    return unique[1] if len(unique) > 1 else None
```

**Verified output:**

```python
>>> second_largest([1200, 450, 1200, 900])
900
>>> second_largest([300, 300])
None
```

---

### Q4. Contact Sheet

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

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

### Q5. Push Failed Readings to the End

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based · **Practice link:** LeetCode 283 – Move Zeroes

```python
def move_zeros(readings):
    non_zero = [r for r in readings if r != 0]
    return non_zero + [0] * (len(readings) - len(non_zero))
```

**Verified output:**

```python
>>> move_zeros([0, 5, 0, 3, 12])
[5, 3, 12, 0, 0]
>>> move_zeros([0, 0])
[0, 0]
```

---

### Q6. Rotate the Week

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 189 – Rotate Array

```python
def rotate(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]
```

**Verified output:**

```python
>>> rotate([1, 2, 3, 4, 5, 6, 7], 3)
[5, 6, 7, 1, 2, 3, 4]
>>> rotate([1, 2], 5)
[2, 1]
>>> rotate([9], 0)
[9]
```

---

### Q7. Three Ways to Count

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

