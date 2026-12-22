# Day-21 — Week 3 Revision

**Python topic:** Mixed: NumPy, pandas cleaning / groupby / merge  
**SQL topic:** Mixed: subqueries, CTEs, windows  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Sort by Two Columns | Easy | Python | Direct |
| Q2 | Most Expensive per Category | Easy | SQL | Direct |
| Q3 | Share Above Target | Easy | Python | Data-based |
| Q4 | Top 2 Earners per Department | Medium | SQL | Situation-based |
| Q5 | Fill with Group Average | Medium | Python | Data-based |
| Q6 | Three Days in a Row | Hard | SQL | Tricky |
| Q7 | Best Seller in Each Category | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Sort by Two Columns

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `sort_staff(df)` that sorts by `dept` A→Z and, within a department, by `salary` high→low.

**Starter code:**

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya"],
    "dept":   ["Sales", "Data", "Sales", "Data"],
    "salary": [60000, 90000, 75000, 85000],
})
```

**Examples:**

```python
>>> sort_staff(staff)
     name   dept  salary
1     Ben   Data   90000
3    Diya   Data   85000
2  Chirag  Sales   75000
0    Asha  Sales   60000
```

---

### Q2. Most Expensive per Category

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return each `category` with its highest product price as `max_price`, ordered by category.

**Expected output:**

| category | max_price |
|---|---|
| Electronics | 2499 |
| Home | 1299 |
| Stationery | 249 |

---

### Q3. Share Above Target

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `pct_above(values, target)` that returns the percentage of values that are **at least** `target`,
rounded to 1 decimal, using NumPy (hint: the mean of a boolean array).

**Examples:**

```python
>>> pct_above([12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000], 15000)
62.5
```

---

### Q4. Top 2 Earners per Department

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** Similar to LeetCode 185 – Department Top Three Salaries

Return `department_name`, `name` and `salary` of the **top 2 distinct salaries in each department**
(if two people share a salary, both appear). Order by department, then salary descending.

**Expected output:**

| department_name | name | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Analytics | Rahul Verma | 95000 |
| Engineering | Farhan Sheikh | 165000 |
| Engineering | Karan Malhotra | 160000 |
| Marketing | Tarun Joshi | 110000 |
| Marketing | Nikita Bose | 72000 |
| Sales | Manish Yadav | 105000 |
| Sales | Ritu Singh | 65000 |

---

### Q5. Fill with Group Average

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based

Write `fill_group_mean(df)` that fills missing `rating` values with the **average rating of the same category**
(rounded to 1 decimal).

**Starter code:**

```python
import pandas as pd
import numpy as np
reviews = pd.DataFrame({
    "product":  ["Mouse", "Hub", "Keyboard", "Mug", "Lamp", "Bottle"],
    "category": ["Electronics", "Electronics", "Electronics", "Home", "Home", "Home"],
    "rating":   [4.5, np.nan, 4.0, 3.5, np.nan, 4.2],
})
```

**Examples:**

```python
>>> fill_group_mean(reviews)
    product     category  rating
0     Mouse  Electronics     4.5
1       Hub  Electronics     4.2
2  Keyboard  Electronics     4.0
3       Mug         Home     3.5
4      Lamp         Home     3.8
5    Bottle         Home     4.2
```

---

### Q6. Three Days in a Row

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 180 – Consecutive Numbers

Return the `user_id` of users who logged in on **at least 3 consecutive calendar days**.
Note that a user may have duplicate login rows on the same day.

**Expected output:**

| user_id |
|---|
| 1 |
| 3 |

---

### Q7. Best Seller in Each Category

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `best_sellers(df)` that returns, for each category, the product with the highest revenue (`price × units`)
and that revenue. Return a DataFrame with columns `category`, `product`, `revenue`, sorted by category.

**Starter code:**

```python
import pandas as pd
sales = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
    "units":    [6, 4, 3, 15, 9, 4, 12],
})
```

**Examples:**

```python
>>> best_sellers(sales)
      category   product  revenue
0  Electronics  Keyboard     9996
1         Home      Lamp     5196
2   Stationery  Notebook     3735
```

