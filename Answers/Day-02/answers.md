# Day-02 — Answers

Questions: [Practise_Questions/Day-02/questions.md](../../Practise_Questions/Day-02/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Fizz Buzz Sale Tags

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 412 – Fizz Buzz

```python
# Number of shelf slots to tag
n = 15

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

print(fizz_buzz(n))
```

**Verified output:**

```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Running Revenue

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 1480 – Running Sum of 1d Array

```python
# Andheri store revenue, 2025-06-01 to 2025-06-08 (from the daily_sales table)
andheri_revenue = [12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000]

# A store that opened yesterday
new_store_revenue = [5000]

def running_sum(revenue):
    out, total = [], 0
    for r in revenue:
        total += r
        out.append(total)
    return out

print(running_sum(andheri_revenue))
print(running_sum(new_store_revenue))
```

**Verified output:**

```text
[12000, 27000, 38000, 56000, 73500, 94500, 103500, 119500]
[5000]
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Longest Step Streak

**Level:** 🔴 Hard · **Type:** Situation-based · **Practice link:** Similar to LeetCode 485 – Max Consecutive Ones

```python
# Daily step counts for two users over the same days
riya_steps = [8000, 12000, 10500, 4000, 11000, 10000, 10001, 9999]
sam_steps = [500, 600]
goal = 10000

def longest_streak(steps, goal):
    best = current = 0
    for s in steps:
        if s >= goal:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best

print("Riya:", longest_streak(riya_steps, goal))
print("Sam:", longest_streak(sam_steps, goal))
```

**Verified output:**

```text
Riya: 3
Sam: 0
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Unique Customer Cities

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Top 3 Expensive Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Latest App Orders

**Level:** 🟠 Medium · **Type:** Indirect · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Second Highest Salary

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 176 – Second Highest Salary · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

