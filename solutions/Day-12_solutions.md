# Day-12 — Solutions

Questions: [../Practise_Questions/Day-12/questions.md](../Practise_Questions/Day-12/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Product Class

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_tax(self, rate=0.18):
        return round(self.price * (1 + rate), 2)
```

**Verified output:**

```python
>>> Product('Mouse', 799).price_with_tax()
942.82
>>> Product('Pen', 100).price_with_tax(0.05)
105.0
```

---

### Q2. Premium or Budget

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT product_name, price,
       CASE WHEN price >= 1500 THEN 'Premium' ELSE 'Budget' END AS segment
FROM products
ORDER BY price DESC;
```

**Output:**

| product_name | price | segment |
|---|---|---|
| Mechanical Keyboard | 2499 | Premium |
| Laptop Stand | 1899 | Premium |
| USB-C Hub | 1599 | Premium |
| Desk Lamp | 1299 | Budget |
| Wireless Mouse | 799 | Budget |
| Water Bottle | 499 | Budget |
| Coffee Mug | 349 | Budget |
| Notebook Pack | 249 | Budget |
| Gel Pen Set | 149 | Budget |
| Sticky Notes | 99 | Budget |

---

### Q3. Order Outcomes

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

```sql
SELECT CASE
         WHEN status = 'delivered' THEN 'Success'
         WHEN status IN ('cancelled', 'returned') THEN 'Failed'
         ELSE 'In progress'
       END AS outcome,
       COUNT(*) AS orders
FROM orders
GROUP BY outcome
ORDER BY orders DESC;
```

**Output:**

| outcome | orders |
|---|---|
| Success | 15 |
| Failed | 3 |
| In progress | 2 |

---

### Q4. Wallet Account

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient balance")
        self.balance -= amount

def simulate(steps):
    w, errors = Wallet(), 0
    for action, amount in steps:
        try:
            getattr(w, action)(amount)
        except ValueError:
            errors += 1
    return w.balance, errors
```

**Verified output:**

```python
>>> simulate([('deposit', 500), ('withdraw', 200), ('withdraw', 400), ('deposit', 100)])
(400, 1)
```

---

### Q5. Salary Bands

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect · **Practice link:** Similar to LeetCode 1907 – Count Salary Categories

```sql
SELECT CASE
         WHEN salary IS NULL THEN 'Unknown'
         WHEN salary < 80000 THEN 'Low'
         WHEN salary <= 120000 THEN 'Average'
         ELSE 'High'
       END AS band,
       COUNT(*) AS employees
FROM employees
GROUP BY band
ORDER BY band;
```

**Output:**

| band | employees |
|---|---|
| Average | 6 |
| High | 3 |
| Low | 3 |
| Unknown | 1 |

> 💡 Put the NULL check first — otherwise NULL salaries fall through to the ELSE branch and are counted as High.

---

### Q6. The Shared Team List

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
class Team:
    count = 0

    def __init__(self, name):
        self.name = name
        self.members = []
        Team.count += 1

    def add(self, person):
        self.members.append(person)

def demo():
    Team.count = 0
    a, b = Team("A"), Team("B")
    a.add("Asha")
    b.add("Ben")
    return a.members, b.members, Team.count
```

**Verified output:**

```python
>>> demo()
(['Asha'], ['Ben'], 2)
```

---

### Q7. Channel Split by Month

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
SELECT SUBSTR(order_date, 1, 7) AS month,
       SUM(CASE WHEN channel = 'app' THEN 1 ELSE 0 END) AS app_orders,
       SUM(CASE WHEN channel = 'web' THEN 1 ELSE 0 END) AS web_orders
FROM orders
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY month;
```

**Output:**

| month | app_orders | web_orders |
|---|---|---|
| 2025-01 | 1 | 1 |
| 2025-02 | 2 | 1 |
| 2025-03 | 2 | 2 |
| 2025-04 | 3 | 1 |
| 2025-05 | 2 | 1 |
| 2025-06 | 2 | 2 |

