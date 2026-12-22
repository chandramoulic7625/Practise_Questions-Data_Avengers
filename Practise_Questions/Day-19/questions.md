# Day-19 — groupby & Ranking Windows

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | groupby, agg, value_counts, transform | 4 (2 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | ROW_NUMBER, RANK, DENSE_RANK | 3 (1 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Sales per Region](#py-1) — Easy · Direct
- 🐍 [PY-2 · Order Status Counts](#py-2) — Easy · Data-based
- 🐍 [PY-3 · Category Report Card](#py-3) — Medium · Indirect
- 🐍 [PY-4 · Share of Department Payroll](#py-4) — Hard · Tricky
- 🗄️ [SQL-1 · Price Rank](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Latest Order per Customer](#sql-2) — Medium · Situation-based
- 🗄️ [SQL-3 · Three Ranking Functions](#sql-3) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Sales per Region

**Level:** 🟢 Easy · **Type:** Direct

Write `region_sales(df)` that returns total `sales` per `region` as a Series, highest first.

**Input** — run this first:

```python
import pandas as pd
sales = pd.DataFrame({
    "region": ["North", "South", "North", "East", "South", "East"],
    "sales":  [1200, 800, 450, 1500, 300, 200],
})
```

**Test** — run this after writing your function:

```python
print(region_sales(sales))
```

**Expected output:**

```text
region
East     1700
North    1650
South    1100
Name: sales, dtype: int64
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Order Status Counts

**Level:** 🟢 Easy · **Type:** Data-based

Write `status_counts(df)` that returns how many orders are in each `status` using `value_counts()`.

**Input** — run this first:

```python
import pandas as pd
orders = pd.DataFrame({"order_id": range(1, 8),
                       "status": ["delivered", "pending", "delivered", "cancelled", "delivered", "pending", "delivered"]})
```

**Test** — run this after writing your function:

```python
print(status_counts(orders))
```

**Expected output:**

```text
status
delivered    4
pending      2
cancelled    1
Name: count, dtype: int64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Category Report Card

**Level:** 🟠 Medium · **Type:** Indirect

For each `category`, the buyer wants: number of products, average price (2 decimals) and the highest price.
Write `report(df)` using **named aggregation** so the columns are called `products`, `avg_price` and `max_price`.

**Input** — run this first:

```python
import pandas as pd
catalogue = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
})
```

**Test** — run this after writing your function:

```python
print(report(catalogue))
```

**Expected output:**

```text
             products  avg_price  max_price
category                                   
Electronics         3    1632.33       2499
Home                2     824.00       1299
Stationery          2     199.00        249
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Share of Department Payroll

**Level:** 🔴 Hard · **Type:** Tricky

Write `payroll_share(df)` that adds a column `share_pct` — each employee's salary as a percentage of their
department's total salary, rounded to 1 decimal. The DataFrame must keep **all original rows** (hint: `transform`).

**Input** — run this first:

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "Data", "Sales"],
    "salary": [90000, 60000, 60000, 50000, 40000],
})
```

**Test** — run this after writing your function:

```python
print(payroll_share(staff))
```

**Expected output:**

```text
     name   dept  salary  share_pct
0    Asha   Data   90000       45.0
1     Ben  Sales   60000       60.0
2  Chirag   Data   60000       30.0
3    Diya   Data   50000       25.0
4    Esha  Sales   40000       40.0
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Products.csv](../../datasets/csv/AvengerMart_Products.csv) · [AvengerMart_Orders.csv](../../datasets/csv/AvengerMart_Orders.csv) · [AvengerMart_Employees.csv](../../datasets/csv/AvengerMart_Employees.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Price Rank

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

Return `product_name`, `price` and `price_rank` (1 = most expensive) using `RANK()`.

**Expected output:**

| product_name | price | price_rank |
|---|---|---|
| Mechanical Keyboard | 2499 | 1 |
| Laptop Stand | 1899 | 2 |
| USB-C Hub | 1599 | 3 |
| Desk Lamp | 1299 | 4 |
| Wireless Mouse | 799 | 5 |
| Water Bottle | 499 | 6 |
| Coffee Mug | 349 | 7 |
| Notebook Pack | 249 | 8 |
| Gel Pen Set | 149 | 9 |
| Sticky Notes | 99 | 10 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Latest Order per Customer

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

The CRM tool needs each customer's **most recent order**. Return `customer_id`, `order_id` and `order_date`,
ordered by `customer_id`. Use `ROW_NUMBER()`.

**Expected output:**

| customer_id | order_id | order_date |
|---|---|---|
| 1 | 1016 | 2025-05-28 |
| 2 | 1013 | 2025-04-20 |
| 3 | 1020 | 2025-06-25 |
| 4 | 1010 | 2025-04-01 |
| 5 | 1015 | 2025-05-15 |
| 6 | 1019 | 2025-06-18 |
| 7 | 1011 | 2025-04-05 |
| 8 | 1012 | 2025-04-12 |
| 9 | 1017 | 2025-06-03 |
| 10 | 1018 | 2025-06-10 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Three Ranking Functions

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

For employees with a known salary, return `name`, `salary`, and three columns computed with salary descending:
`row_num` (ROW_NUMBER), `rnk` (RANK) and `dense_rnk` (DENSE_RANK). Order by salary descending, then name.

Look at the two employees with 120000 — what does each function do with the tie, and what happens to the next rank?

**Expected output:**

| name | salary | row_num | rnk | dense_rnk |
|---|---|---|---|---|
| Farhan Sheikh | 165000 | 1 | 1 | 1 |
| Karan Malhotra | 160000 | 2 | 2 | 2 |
| Anita Desai | 150000 | 3 | 3 | 3 |
| Lakshmi Rao | 120000 | 4 | 4 | 4 |
| Priya Menon | 120000 | 5 | 4 | 4 |
| Tarun Joshi | 110000 | 6 | 6 | 5 |
| Manish Yadav | 105000 | 7 | 7 | 6 |
| Rahul Verma | 95000 | 8 | 8 | 7 |
| Sneha Kulkarni | 88000 | 9 | 9 | 8 |
| Ayesha Siddiqui | 78000 | 10 | 10 | 9 |
| Nikita Bose | 72000 | 11 | 11 | 10 |
| Ritu Singh | 65000 | 12 | 12 | 11 |


---

✅ Done? Check your work in [Answers/Day-19/answers.md](../../Answers/Day-19/answers.md)

