# Day-22 — Reshaping & Running Totals

**Python topic:** melt, pivot, pivot_table, np.select  
**SQL topic:** Running totals and moving averages (window frames)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Wide to Long | Easy | Python | Direct |
| Q2 | Running Revenue Total | Easy | SQL | Direct |
| Q3 | Long to Wide | Easy | Python | Data-based |
| Q4 | 3-Day Moving Average | Medium | SQL | Situation-based |
| Q5 | Channel × Status Matrix | Medium | Python | Indirect |
| Q6 | Company-wide 3-Day Trend | Hard | SQL | Tricky |
| Q7 | Vectorised Shipping Class | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Wide to Long

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 2890 – Reshape Data: Melt

Quarterly sales are stored wide (one column per quarter). Write `to_long(df)` that melts them into columns
`product`, `quarter`, `sales`.

**Starter code:**

```python
import pandas as pd
report = pd.DataFrame({"product": ["Mouse", "Lamp"], "quarter_1": [120, 40], "quarter_2": [135, 55], "quarter_3": [90, 70]})
```

**Examples:**

```python
>>> to_long(report)
  product    quarter  sales
0   Mouse  quarter_1    120
1    Lamp  quarter_1     40
2   Mouse  quarter_2    135
3    Lamp  quarter_2     55
4   Mouse  quarter_3     90
5    Lamp  quarter_3     70
```

---

### Q2. Running Revenue Total

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

For the **Andheri** store, return `sale_date`, `revenue` and `running_total` (cumulative revenue up to that day).

**Expected output:**

| sale_date | revenue | running_total |
|---|---|---|
| 2025-06-01 | 12000 | 12000 |
| 2025-06-02 | 15000 | 27000 |
| 2025-06-03 | 11000 | 38000 |
| 2025-06-04 | 18000 | 56000 |
| 2025-06-05 | 17500 | 73500 |
| 2025-06-06 | 21000 | 94500 |
| 2025-06-07 | 9000 | 103500 |
| 2025-06-08 | 16000 | 119500 |

---

### Q3. Long to Wide

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 2889 – Reshape Data: Pivot

Write `to_wide(df)` that pivots the temperature log so there is one row per `month` and one column per `city`.

**Starter code:**

```python
import pandas as pd
weather = pd.DataFrame({
    "city":  ["Delhi", "Delhi", "Mumbai", "Mumbai"],
    "month": ["Jan", "Feb", "Jan", "Feb"],
    "temperature": [14, 18, 24, 25],
})
```

**Examples:**

```python
>>> to_wide(weather)
city   Delhi  Mumbai
month               
Feb       18      25
Jan       14      24
```

---

### Q4. 3-Day Moving Average

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Daily revenue is noisy. For **Andheri**, return `sale_date`, `revenue` and `moving_avg_3d` — the average of the
current day and the two previous days (fewer days at the start), rounded to 2 decimals.

**Expected output:**

| sale_date | revenue | moving_avg_3d |
|---|---|---|
| 2025-06-01 | 12000 | 12000.0 |
| 2025-06-02 | 15000 | 13500.0 |
| 2025-06-03 | 11000 | 12666.67 |
| 2025-06-04 | 18000 | 14666.67 |
| 2025-06-05 | 17500 | 15500.0 |
| 2025-06-06 | 21000 | 18833.33 |
| 2025-06-07 | 9000 | 15833.33 |
| 2025-06-08 | 16000 | 15333.33 |

---

### Q5. Channel × Status Matrix

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

Ops wants a grid with order channels as rows, statuses as columns and the number of orders in each cell (0 where none).
Write `status_grid(df)` using `pivot_table`.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({
    "order_id": range(1, 9),
    "channel":  ["app", "web", "app", "web", "app", "app", "web", "app"],
    "status":   ["delivered", "delivered", "cancelled", "returned", "delivered", "pending", "delivered", "delivered"],
})
```

**Examples:**

```python
>>> status_grid(orders)
status   cancelled  delivered  pending  returned
channel                                         
app              1          3        1         0
web              0          2        0         1
```

---

### Q6. Company-wide 3-Day Trend

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1321 – Restaurant Growth

Combine both stores into one daily total, then return `sale_date`, `total_revenue`, `sum_3d` and `avg_3d`
(rounded to 2 decimals) over the current and previous two days — but **only from the first date that has a full
3 days of history**.

**Expected output:**

| sale_date | total_revenue | sum_3d | avg_3d |
|---|---|---|---|
| 2025-06-03 | 25000 | 70500 | 23500.0 |
| 2025-06-04 | 31000 | 80500 | 26833.33 |
| 2025-06-05 | 30500 | 86500 | 28833.33 |
| 2025-06-06 | 41000 | 102500 | 34166.67 |
| 2025-06-07 | 31000 | 102500 | 34166.67 |
| 2025-06-08 | 24000 | 96000 | 32000.0 |

---

### Q7. Vectorised Shipping Class

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Classify each parcel without `apply` or loops:
- `Heavy` if weight > 20 kg
- `Express` if distance < 50 km (and not heavy)
- `Standard` otherwise

Write `ship_class(df)` that returns the classes as a list, using `np.select`. Why is this faster than `df.apply(..., axis=1)`?

**Starter code:**

```python
import pandas as pd
parcels = pd.DataFrame({"weight": [2, 25, 8, 30, 1], "distance": [20, 10, 300, 600, 49]})
```

**Examples:**

```python
>>> ship_class(parcels)
['Express', 'Heavy', 'Standard', 'Heavy', 'Express']
```

