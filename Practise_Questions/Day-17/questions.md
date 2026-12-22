# Day-17 — pandas Basics & CTEs

**Python topic:** DataFrame creation, selection with loc, nlargest  
**SQL topic:** Common Table Expressions (WITH)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | DataFrame Size | Easy | Python | Direct |
| Q2 | Select Delhi Customers | Easy | Python | Data-based |
| Q3 | Big Orders with a CTE | Easy | SQL | Direct |
| Q4 | Top Earners | Medium | Python | Situation-based |
| Q5 | Customer Tiers | Medium | SQL | Indirect |
| Q6 | Price Hike the Right Way | Hard | Python | Tricky |
| Q7 | New Customers per Month | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. DataFrame Size

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 2878 – Get the Size of a DataFrame

Write `df_size(data)` that builds a DataFrame from a dictionary of lists and returns `[rows, columns]`.

**Examples:**

```python
>>> df_size({'player_id': [1, 2, 3], 'name': ['A', 'B', 'C'], 'age': [21, 25, 30]})
[3, 3]
```

---

### Q2. Select Delhi Customers

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 2880 – Select Data

Using the starter DataFrame, write `delhi(df)` that returns only the `name` and `age` columns for customers from Delhi.

**Starter code:**

```python
import pandas as pd
customers = pd.DataFrame({
    "name": ["Asha", "Ben", "Chirag", "Diya"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
    "age":  [28, 35, 41, 23],
})
```

**Examples:**

```python
>>> delhi(customers)
     name  age
0    Asha   28
2  Chirag   41
```

---

### Q3. Big Orders with a CTE

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Using a CTE that first calculates each order's total, return `order_id` and `order_total` for orders whose total
is **above 3000**, ordered by `order_id`.

**Expected output:**

| order_id | order_total |
|---|---|
| 1013 | 3198 |
| 1020 | 3798 |

---

### Q4. Top Earners

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

HR wants the 3 highest-paid employees. Write `top_earners(df, n=3)` that returns the `name` and `salary` columns of
the `n` highest salaries, highest first, with the index reset.

**Starter code:**

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "HR", "Sales"],
    "salary": [92000, 61000, 120000, 58000, 99000],
})
```

**Examples:**

```python
>>> top_earners(staff)
     name  salary
0  Chirag  120000
1    Esha   99000
2    Asha   92000
```

---

### Q5. Customer Tiers

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

Customers are tiered on total spend across all their orders: `Gold` (5000 or more), `Silver` (2000–4999), `Bronze` (below 2000).
Return each `tier` with the number of customers as `customers`, ordered by `customers` descending.

**Expected output:**

| tier | customers |
|---|---|
| Silver | 6 |
| Gold | 3 |
| Bronze | 1 |

---

### Q6. Price Hike the Right Way

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Increase the price of every **Electronics** product by 10% (rounded to the nearest integer) and return the updated DataFrame.

Many people write `df[df['category'] == 'Electronics']['price'] = ...` — explain why that does not change `df`,
and use `.loc` instead. Work on a copy so the original is not modified.

**Starter code:**

```python
import pandas as pd
products = pd.DataFrame({
    "product":  ["Mouse", "Notebook", "Hub", "Lamp"],
    "category": ["Electronics", "Stationery", "Electronics", "Home"],
    "price":    [799, 249, 1599, 1299],
})
```

**Examples:**

```python
>>> hike(products)
    product     category  price
0     Mouse  Electronics    879
1  Notebook   Stationery    249
2       Hub  Electronics   1759
3      Lamp         Home   1299
```

---

### Q7. New Customers per Month

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

A *new customer* in a month is someone whose **first ever order** was placed in that month.
Using CTEs, return `month` (`YYYY-MM`) and `new_customers`, in month order.

**Expected output:**

| month | new_customers |
|---|---|
| 2025-01 | 2 |
| 2025-02 | 2 |
| 2025-03 | 2 |
| 2025-04 | 2 |
| 2025-05 | 1 |
| 2025-06 | 1 |

