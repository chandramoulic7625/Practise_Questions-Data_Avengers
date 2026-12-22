# Day-19 — groupby & Ranking Windows

**Python topic:** groupby, agg, value_counts, transform  
**SQL topic:** ROW_NUMBER, RANK, DENSE_RANK  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Sales per Region | Easy | Python | Direct |
| Q2 | Price Rank | Easy | SQL | Direct |
| Q3 | Order Status Counts | Easy | Python | Data-based |
| Q4 | Latest Order per Customer | Medium | SQL | Situation-based |
| Q5 | Category Report Card | Medium | Python | Indirect |
| Q6 | Three Ranking Functions | Hard | SQL | Tricky |
| Q7 | Share of Department Payroll | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Sales per Region

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `region_sales(df)` that returns total `sales` per `region` as a Series, highest first.

**Starter code:**

```python
import pandas as pd
sales = pd.DataFrame({
    "region": ["North", "South", "North", "East", "South", "East"],
    "sales":  [1200, 800, 450, 1500, 300, 200],
})
```

**Examples:**

```python
>>> region_sales(sales)
region
East     1700
North    1650
South    1100
```

---

### Q2. Price Rank

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Order Status Counts

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `status_counts(df)` that returns how many orders are in each `status` using `value_counts()`.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({"order_id": range(1, 8),
                       "status": ["delivered", "pending", "delivered", "cancelled", "delivered", "pending", "delivered"]})
```

**Examples:**

```python
>>> status_counts(orders)
status
delivered    4
pending      2
cancelled    1
```

---

### Q4. Latest Order per Customer

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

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

### Q5. Category Report Card

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

For each `category`, the buyer wants: number of products, average price (2 decimals) and the highest price.
Write `report(df)` using **named aggregation** so the columns are called `products`, `avg_price` and `max_price`.

**Starter code:**

```python
import pandas as pd
catalogue = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
})
```

**Examples:**

```python
>>> report(catalogue)
             products  avg_price  max_price
category                                   
Electronics         3    1632.33       2499
Home                2     824.00       1299
Stationery          2     199.00        249
```

---

### Q6. Three Ranking Functions

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

### Q7. Share of Department Payroll

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `payroll_share(df)` that adds a column `share_pct` — each employee's salary as a percentage of their
department's total salary, rounded to 1 decimal. The DataFrame must keep **all original rows** (hint: `transform`).

**Starter code:**

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "Data", "Sales"],
    "salary": [90000, 60000, 60000, 50000, 40000],
})
```

**Examples:**

```python
>>> payroll_share(staff)
     name   dept  salary  share_pct
0    Asha   Data   90000       45.0
1     Ben  Sales   60000       60.0
2  Chirag   Data   60000       30.0
3    Diya   Data   50000       25.0
4    Esha  Sales   40000       40.0
```

