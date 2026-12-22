# Day-11 — Files & Multi-table Joins

**Python topic:** Reading CSV and JSON files  
**SQL topic:** Joining 3+ tables, joins with filters  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Count Data Rows | Easy | Python | Direct |
| Q2 | Inside Order 1005 | Easy | SQL | Direct |
| Q3 | Active Users from JSON | Easy | Python | Data-based |
| Q4 | Biggest Delivered Orders | Medium | SQL | Situation-based |
| Q5 | Revenue per Region from CSV | Medium | Python | Situation-based |
| Q6 | Robust CSV Total | Hard | Python | Tricky |
| Q7 | Headcount for Every Department | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Count Data Rows

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `count_rows(path)` that returns the number of **data rows** in a CSV file (do not count the header).
Use the `csv` module.

**Starter code:**

```python
# creates the sample file used by the examples
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n')
```

**Examples:**

```python
>>> count_rows('sales.csv')
4
```

---

### Q2. Inside Order 1005

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `product_name` and `quantity` for every product in order **1005**.

**Expected output:**

| product_name | quantity |
|---|---|
| USB-C Hub | 1 |
| Gel Pen Set | 4 |

---

### Q3. Active Users from JSON

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

An API returns a JSON string. Write `active_names(json_text)` that returns the names of users whose `active` flag is true.

**Examples:**

```python
>>> active_names('[{"name": "Asha", "active": true}, {"name": "Ben", "active": false}, {"name": "Chirag", "active": true}]')
['Asha', 'Chirag']
```

---

### Q4. Biggest Delivered Orders

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

For the monthly review, show the **5 biggest delivered orders**: `order_id`, customer `name` and `order_total`
(sum of `quantity × unit_price`), biggest first.

**Expected output:**

| order_id | name | order_total |
|---|---|---|
| 1020 | Kabir Khan | 3798 |
| 1013 | Diya Sharma | 3198 |
| 1014 | Neha Gupta | 2796 |
| 1009 | Meera Iyer | 2788 |
| 1011 | Arjun Nair | 2698 |

---

### Q5. Revenue per Region from CSV

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Write `revenue_by_region(path)` that reads the CSV with `csv.DictReader` and returns a dictionary
`{region: total_amount}` sorted by region name.

**Starter code:**

```python
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n5,South,300\n')
```

**Examples:**

```python
>>> revenue_by_region('sales.csv')
{'East': 1500, 'North': 1650, 'South': 1100}
```

---

### Q6. Robust CSV Total

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

A messy export has blank lines, missing amounts and text in the amount column.
Write `robust_total(path)` that returns `(total, skipped)` — the sum of all valid amounts (they may have decimals)
and the number of **non-blank** rows that were skipped.

**Starter code:**

```python
with open('messy.csv', 'w') as f:
    f.write('order_id,amount\n1,1200\n\n2,abc\n3,\n4,99.5\n5,300\n')
```

**Examples:**

```python
>>> robust_total('messy.csv')
(1599.5, 2)
```

---

### Q7. Headcount for Every Department

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return **every** `department_name` with its number of employees as `headcount` — departments with nobody must show `0`.
Order by `headcount` descending, then department name.

**Expected output:**

| department_name | headcount |
|---|---|
| Engineering | 4 |
| Analytics | 3 |
| Sales | 3 |
| Marketing | 2 |
| Finance | 0 |

