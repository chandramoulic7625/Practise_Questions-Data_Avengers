# Day-21 — Solutions

Questions: [../Practise_Questions/Day-21/questions.md](../Practise_Questions/Day-21/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Sort by Two Columns

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya"],
    "dept":   ["Sales", "Data", "Sales", "Data"],
    "salary": [60000, 90000, 75000, 85000],
})

def sort_staff(df):
    return df.sort_values(["dept", "salary"], ascending=[True, False])
```

**Verified output:**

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

```sql
SELECT category, MAX(price) AS max_price
FROM products
GROUP BY category
ORDER BY category;
```

**Output:**

| category | max_price |
|---|---|
| Electronics | 2499 |
| Home | 1299 |
| Stationery | 249 |

---

### Q3. Share Above Target

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

```python
import numpy as np

def pct_above(values, target):
    return round(float((np.array(values) >= target).mean() * 100), 1)
```

**Verified output:**

```python
>>> pct_above([12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000], 15000)
62.5
```

---

### Q4. Top 2 Earners per Department

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** Similar to LeetCode 185 – Department Top Three Salaries

```sql
WITH ranked AS (
    SELECT e.name, e.salary, d.department_name,
           DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN departments d ON e.department_id = d.department_id
    WHERE e.salary IS NOT NULL
)
SELECT department_name, name, salary
FROM ranked
WHERE rnk <= 2
ORDER BY department_name, salary DESC, name;
```

**Output:**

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

```python
import pandas as pd
import numpy as np
reviews = pd.DataFrame({
    "product":  ["Mouse", "Hub", "Keyboard", "Mug", "Lamp", "Bottle"],
    "category": ["Electronics", "Electronics", "Electronics", "Home", "Home", "Home"],
    "rating":   [4.5, np.nan, 4.0, 3.5, np.nan, 4.2],
})

def fill_group_mean(df):
    out = df.copy()
    group_mean = out.groupby("category")["rating"].transform("mean").round(1)
    out["rating"] = out["rating"].fillna(group_mean)
    return out
```

**Verified output:**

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

```sql
WITH days AS (
    SELECT DISTINCT user_id, login_date FROM user_logins
),
seq AS (
    SELECT user_id, login_date,
           LEAD(login_date, 1) OVER (PARTITION BY user_id ORDER BY login_date) AS next1,
           LEAD(login_date, 2) OVER (PARTITION BY user_id ORDER BY login_date) AS next2
    FROM days
)
SELECT DISTINCT user_id
FROM seq
WHERE next1 = DATE(login_date, '+1 day')
  AND next2 = DATE(login_date, '+2 day')
ORDER BY user_id;
```

**Output:**

| user_id |
|---|
| 1 |
| 3 |

> 💡 Remove duplicate (user, day) rows first — otherwise a repeated day sits between two real consecutive days and breaks the LEAD comparison.

---

### Q7. Best Seller in Each Category

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

```python
import pandas as pd
sales = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
    "units":    [6, 4, 3, 15, 9, 4, 12],
})

def best_sellers(df):
    out = df.assign(revenue=df["price"] * df["units"])
    idx = out.groupby("category")["revenue"].idxmax()
    return out.loc[idx, ["category", "product", "revenue"]].sort_values("category").reset_index(drop=True)
```

**Verified output:**

```python
>>> best_sellers(sales)
      category   product  revenue
0  Electronics  Keyboard     9996
1         Home      Lamp     5196
2   Stationery  Notebook     3735
```

