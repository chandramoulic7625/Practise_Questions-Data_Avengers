# Day-29 — Solutions

Questions: [../Practise_Questions/Day-29/questions.md](../Practise_Questions/Day-29/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Missing Invoice Number

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 268 – Missing Number

```python
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
```

**Verified output:**

```python
>>> missing_number([3, 0, 1])
2
>>> missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1])
8
```

---

### Q2. Third Highest Salary

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct · **Practice link:** LeetCode 177 – Nth Highest Salary

```sql
SELECT DISTINCT salary AS third_highest_salary
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
      FROM employees
      WHERE salary IS NOT NULL) t
WHERE rnk = 3;
```

**Output:**

| third_highest_salary |
|---|
| 150000 |

---

### Q3. First Unique Character

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 387 – First Unique Character in a String

```python
from collections import Counter

def first_unique(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1
```

**Verified output:**

```python
>>> first_unique('leetcode')
0
>>> first_unique('loveleetcode')
2
>>> first_unique('aabb')
-1
```

---

### Q4. Top 3 Salaries per Department

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** LeetCode 185 – Department Top Three Salaries

```sql
WITH ranked AS (
    SELECT d.department_name AS department, e.name AS employee, e.salary,
           DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN departments d ON e.department_id = d.department_id
    WHERE e.salary IS NOT NULL
)
SELECT department, employee, salary
FROM ranked
WHERE rnk <= 3
ORDER BY department, salary DESC, employee;
```

**Output:**

| department | employee | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Analytics | Rahul Verma | 95000 |
| Analytics | Sneha Kulkarni | 88000 |
| Engineering | Farhan Sheikh | 165000 |
| Engineering | Karan Malhotra | 160000 |
| Engineering | Lakshmi Rao | 120000 |
| Engineering | Priya Menon | 120000 |
| Marketing | Tarun Joshi | 110000 |
| Marketing | Nikita Bose | 72000 |
| Sales | Manish Yadav | 105000 |
| Sales | Ritu Singh | 65000 |

---

### Q5. Top k Frequent Products

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 347 – Top K Frequent Elements

```python
from collections import Counter

def top_k(items, k):
    counts = Counter(items)
    return [item for item, _ in sorted(counts.items(), key=lambda t: (-t[1], t[0]))[:k]]
```

**Verified output:**

```python
>>> top_k(['mug', 'pen', 'mug', 'lamp', 'pen', 'mug', 'hub', 'hub'], 2)
['mug', 'hub']
```

---

### Q6. First Orders Delivered

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Situation-based · **Practice link:** Similar to LeetCode 1174 – Immediate Food Delivery II

```sql
WITH firsts AS (
    SELECT customer_id, status,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS rn
    FROM orders
)
SELECT ROUND(100.0 * SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) / COUNT(*), 2)
       AS first_order_delivered_pct
FROM firsts
WHERE rn = 1;
```

**Output:**

| first_order_delivered_pct |
|---|
| 90.0 |

---

### Q7. Product of Everything Else

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 238 – Product of Array Except Self

```python
def except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
```

**Verified output:**

```python
>>> except_self([1, 2, 3, 4])
[24, 12, 8, 6]
>>> except_self([-1, 1, 0, -3, 3])
[0, 0, 9, 0, 0]
```

