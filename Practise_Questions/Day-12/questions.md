# Day-12 — OOP & CASE WHEN

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Classes, objects, methods, attributes | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | CASE WHEN, conditional logic in SQL | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Product Class](#py-1) — Easy · Direct
- 🐍 [PY-2 · Wallet Account](#py-2) — Medium · Situation-based
- 🐍 [PY-3 · The Shared Team List](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · Premium or Budget](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Order Outcomes](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · Salary Bands](#sql-3) — Medium · Indirect
- 🗄️ [SQL-4 · Channel Split by Month](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Product Class

**Level:** 🟢 Easy · **Type:** Direct

Create a class `Product` with attributes `name` and `price`, and a method `price_with_tax(rate=0.18)` that returns
the price including tax, rounded to 2 decimals.

**Input** — run this first:

```python
# No separate input data — the Test cell passes the values directly.
```

**Test** — run this after writing your function:

```python
print(Product('Mouse', 799).price_with_tax())
print(Product('Pen', 100).price_with_tax(0.05))
```

**Expected output:**

```text
942.82
105.0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Wallet Account

**Level:** 🟠 Medium · **Type:** Situation-based

Create a class `Wallet` with:
- `deposit(amount)` — adds money
- `withdraw(amount)` — raises `ValueError("insufficient balance")` if the amount is more than the balance
- a `balance` attribute

Write `simulate(steps)` that applies a list of `('deposit'|'withdraw', amount)` steps and returns
`(final_balance, errors)` where `errors` counts the failed withdrawals.

**Input** — run this first:

```python
# Input data
steps = [('deposit', 500), ('withdraw', 200), ('withdraw', 400), ('deposit', 100)]
```

**Test** — run this after writing your function:

```python
print(simulate(steps))
```

**Expected output:**

```text
(400, 1)
```

---

<a id="py-3"></a>

## 🐍 PY-3 · The Shared Team List

**Level:** 🔴 Hard · **Type:** Tricky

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

**Input** — run this first:

```python
# No separate input data — the Test cell passes the values directly.
```

**Test** — run this after writing your function:

```python
print(demo())
```

**Expected output:**

```text
(['Asha'], ['Ben'], 2)
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Premium or Budget

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Order Outcomes

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

Group orders into outcomes: `delivered` → `Success`; `cancelled` or `returned` → `Failed`; anything else → `In progress`.
Return `outcome` and `orders` (count), ordered by `orders` descending.

**Expected output:**

| outcome | orders |
|---|---|
| Success | 15 |
| Failed | 3 |
| In progress | 2 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Salary Bands

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** Similar to LeetCode 1907 – Count Salary Categories · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Channel Split by Month

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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


---

✅ Done? Check your work in [Answers/Day-12/answers.md](../../Answers/Day-12/answers.md)

