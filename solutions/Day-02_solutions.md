# Day-02 — Solutions

Questions: [../Practise_Questions/Day-02/questions.md](../Practise_Questions/Day-02/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Fizz Buzz Sale Tags

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 412 – Fizz Buzz

```python
def fizz_buzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
```

**Verified output:**

```python
>>> fizz_buzz(15)
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```

---

### Q2. Unique Customer Cities

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT DISTINCT city
FROM customers
ORDER BY city;
```

**Output:**

| city |
|---|
|  Pune |
| Bengaluru |
| Chennai |
| Delhi |
| Hyderabad |
| Kolkata |
| Mumbai |

> 💡 Notice ' Pune' sorts first — it has a leading space. We will clean this on Day 24.

---

### Q3. Top 3 Expensive Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT product_name, price
FROM products
ORDER BY price DESC
LIMIT 3;
```

**Output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |

---

### Q4. Running Revenue

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 1480 – Running Sum of 1d Array

```python
def running_sum(revenue):
    out, total = [], 0
    for r in revenue:
        total += r
        out.append(total)
    return out
```

**Verified output:**

```python
>>> running_sum([12000, 15000, 11000, 18000])
[12000, 27000, 38000, 56000]
>>> running_sum([5])
[5]
```

---

### Q5. Latest App Orders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

```sql
SELECT order_id, order_date, status
FROM orders
WHERE channel = 'app'
ORDER BY order_date DESC
LIMIT 5;
```

**Output:**

| order_id | order_date | status |
|---|---|---|
| 1020 | 2025-06-25 | delivered |
| 1018 | 2025-06-10 | delivered |
| 1016 | 2025-05-28 | delivered |
| 1015 | 2025-05-15 | cancelled |
| 1013 | 2025-04-20 | delivered |

---

### Q6. Longest Step Streak

**Level:** 🔴 Hard · **Language:** Python · **Type:** Situation-based · **Practice link:** Similar to LeetCode 485 – Max Consecutive Ones

```python
def longest_streak(steps, goal):
    best = current = 0
    for s in steps:
        if s >= goal:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best
```

**Verified output:**

```python
>>> longest_streak([8000, 12000, 10500, 4000, 11000, 10000, 10001, 9999], 10000)
3
>>> longest_streak([500, 600], 10000)
0
```

---

### Q7. Second Highest Salary

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 176 – Second Highest Salary

```sql
SELECT DISTINCT salary AS second_highest_salary
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1 OFFSET 1;
```

**Output:**

| second_highest_salary |
|---|
| 160000 |

