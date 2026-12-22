# Day-19 — Answers

Questions: [Practise_Questions/Day-19/questions.md](../../Practise_Questions/Day-19/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Sales per Region

**Level:** 🟢 Easy · **Type:** Direct

```python
import pandas as pd
sales = pd.DataFrame({
    "region": ["North", "South", "North", "East", "South", "East"],
    "sales":  [1200, 800, 450, 1500, 300, 200],
})

def region_sales(df):
    return df.groupby("region")["sales"].sum().sort_values(ascending=False)

print(region_sales(sales))
```

**Verified output:**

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

```python
import pandas as pd
orders = pd.DataFrame({"order_id": range(1, 8),
                       "status": ["delivered", "pending", "delivered", "cancelled", "delivered", "pending", "delivered"]})

def status_counts(df):
    return df["status"].value_counts()

print(status_counts(orders))
```

**Verified output:**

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

```python
import pandas as pd
catalogue = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
})

def report(df):
    out = df.groupby("category").agg(
        products=("price", "count"),
        avg_price=("price", "mean"),
        max_price=("price", "max"),
    )
    out["avg_price"] = out["avg_price"].round(2)
    return out

print(report(catalogue))
```

**Verified output:**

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

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "Data", "Sales"],
    "salary": [90000, 60000, 60000, 50000, 40000],
})

def payroll_share(df):
    out = df.copy()
    dept_total = out.groupby("dept")["salary"].transform("sum")
    out["share_pct"] = (out["salary"] / dept_total * 100).round(1)
    return out

print(payroll_share(staff))
```

**Verified output:**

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

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Price Rank

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

```sql
SELECT product_name, price,
       RANK() OVER (ORDER BY price DESC) AS price_rank
FROM products
ORDER BY price_rank;
```

**Output:**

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

```sql
WITH ranked AS (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
)
SELECT customer_id, order_id, order_date
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
```

**Output:**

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

```sql
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC, name) AS row_num,
       RANK()       OVER (ORDER BY salary DESC)       AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC)       AS dense_rnk
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC, name;
```

**Output:**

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

