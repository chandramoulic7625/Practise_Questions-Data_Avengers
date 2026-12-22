# Day-12 — OOP & CASE WHEN

**Python topic:** Classes, objects, methods, attributes  
**SQL topic:** CASE WHEN, conditional logic in SQL  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Product Class | Easy | Python | Direct |
| Q2 | Premium or Budget | Easy | SQL | Direct |
| Q3 | Order Outcomes | Easy | SQL | Data-based |
| Q4 | Wallet Account | Medium | Python | Situation-based |
| Q5 | Salary Bands | Medium | SQL | Indirect |
| Q6 | The Shared Team List | Hard | Python | Tricky |
| Q7 | Channel Split by Month | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Product Class

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Create a class `Product` with attributes `name` and `price`, and a method `price_with_tax(rate=0.18)` that returns
the price including tax, rounded to 2 decimals.

**Examples:**

```python
>>> Product('Mouse', 799).price_with_tax()
942.82
>>> Product('Pen', 100).price_with_tax(0.05)
105.0
```

---

### Q2. Premium or Budget

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `product_name`, `price` and a `segment` column that says `Premium` when the price is 1500 or more,
otherwise `Budget`. Order by price descending.

**Expected output:**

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

Group orders into outcomes: `delivered` → `Success`; `cancelled` or `returned` → `Failed`; anything else → `In progress`.
Return `outcome` and `orders` (count), ordered by `orders` descending.

**Expected output:**

| outcome | orders |
|---|---|
| Success | 15 |
| Failed | 3 |
| In progress | 2 |

---

### Q4. Wallet Account

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Create a class `Wallet` with:
- `deposit(amount)` — adds money
- `withdraw(amount)` — raises `ValueError("insufficient balance")` if the amount is more than the balance
- a `balance` attribute

Write `simulate(steps)` that applies a list of `('deposit'|'withdraw', amount)` steps and returns
`(final_balance, errors)` where `errors` counts the failed withdrawals.

**Examples:**

```python
>>> simulate([('deposit', 500), ('withdraw', 200), ('withdraw', 400), ('deposit', 100)])
(400, 1)
```

---

### Q5. Salary Bands

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect · **Practice link:** Similar to LeetCode 1907 – Count Salary Categories

HR uses three bands: `Low` (below 80,000), `Average` (80,000 to 120,000 inclusive) and `High` (above 120,000).
Employees without a salary go into `Unknown`.
Return `band` and `employees` (count) for every band that has employees, ordered by band name.

**Expected output:**

| band | employees |
|---|---|
| Average | 6 |
| High | 3 |
| Low | 3 |
| Unknown | 1 |

---

### Q6. The Shared Team List

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

This class has a bug: adding a member to one team also adds it to every other team.

```python
class Team:
    members = []
    def __init__(self, name):
        self.name = name
    def add(self, person):
        self.members.append(person)
```

Fix it so each team has its own list, and add a **class attribute** `count` that tracks how many teams were created.
Write `demo()` that creates teams A and B, adds `'Asha'` to A and `'Ben'` to B, and returns
`(A.members, B.members, Team.count)`.

**Examples:**

```python
>>> demo()
(['Asha'], ['Ben'], 2)
```

---

### Q7. Channel Split by Month

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return one row per month (`YYYY-MM`) with two columns: `app_orders` and `web_orders`, in month order.
Do it **without** writing two separate queries.

**Expected output:**

| month | app_orders | web_orders |
|---|---|---|
| 2025-01 | 1 | 1 |
| 2025-02 | 2 | 1 |
| 2025-03 | 2 | 2 |
| 2025-04 | 3 | 1 |
| 2025-05 | 2 | 1 |
| 2025-06 | 2 | 2 |

