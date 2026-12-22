# Day-11 — Files & Multi-table Joins

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Reading CSV and JSON files | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Joining 3+ tables, joins with filters | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Count Data Rows](#py-1) — Easy · Direct
- 🐍 [PY-2 · Active Users from JSON](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Revenue per Region from CSV](#py-3) — Medium · Situation-based
- 🐍 [PY-4 · Robust CSV Total](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Inside Order 1005](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Biggest Delivered Orders](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Headcount for Every Department](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Count Data Rows

**Level:** 🟢 Easy · **Type:** Direct

Write `count_rows(path)` that returns the number of **data rows** in a CSV file (do not count the header).
Use the `csv` module.

**Input** — run this first:

```python
# creates the sample file used by the examples
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n')
```

**Test** — run this after writing your function:

```python
print(count_rows('sales.csv'))
```

**Expected output:**

```text
4
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Active Users from JSON

**Level:** 🟢 Easy · **Type:** Data-based

An API returns a JSON string. Write `active_names(json_text)` that returns the names of users whose `active` flag is true.

**Input** — run this first:

```python
# Input data
json_text = '[{"name": "Asha", "active": true}, {"name": "Ben", "active": false}, {"name": "Chirag", "active": true}]'
```

**Test** — run this after writing your function:

```python
print(active_names(json_text))
```

**Expected output:**

```text
['Asha', 'Chirag']
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Revenue per Region from CSV

**Level:** 🟠 Medium · **Type:** Situation-based

Write `revenue_by_region(path)` that reads the CSV with `csv.DictReader` and returns a dictionary
`{region: total_amount}` sorted by region name.

**Input** — run this first:

```python
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\n1,North,1200\n2,South,800\n3,North,450\n4,East,1500\n5,South,300\n')
```

**Test** — run this after writing your function:

```python
print(revenue_by_region('sales.csv'))
```

**Expected output:**

```text
{'East': 1500, 'North': 1650, 'South': 1100}
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Robust CSV Total

**Level:** 🔴 Hard · **Type:** Tricky

A messy export has blank lines, missing amounts and text in the amount column.
Write `robust_total(path)` that returns `(total, skipped)` — the sum of all valid amounts (they may have decimals)
and the number of **non-blank** rows that were skipped.

**Input** — run this first:

```python
with open('messy.csv', 'w') as f:
    f.write('order_id,amount\n1,1200\n\n2,abc\n3,\n4,99.5\n5,300\n')
```

**Test** — run this after writing your function:

```python
print(robust_total('messy.csv'))
```

**Expected output:**

```text
(1599.5, 2)
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Customers.csv](../../datasets/csv/AvengerMart_Customers.csv) · [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Order_Items.csv](../../datasets/csv/AvengerMart_Order_Items.csv) · [AvengerMart_Departments.csv](../../datasets/csv/AvengerMart_Departments.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Inside Order 1005

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

Return `product_name` and `quantity` for every product in order **1005**.

**Expected output:**

| product_name | quantity |
|---|---|
| USB-C Hub | 1 |
| Gel Pen Set | 4 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Biggest Delivered Orders

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv), [`orders`](../../datasets/csv/AvengerMart_Orders.csv), [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Headcount for Every Department

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`departments`](../../datasets/csv/AvengerMart_Departments.csv), [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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


---

✅ Done? Check your work in [Answers/Day-11/answers.md](../../Answers/Day-11/answers.md)

