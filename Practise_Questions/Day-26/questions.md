# Day-26 — Visual-ready Data & Growth Metrics

**Python topic:** Preparing data for charts (matplotlib), histograms, indexing to 100  
**SQL topic:** Monthly revenue, month-over-month growth, signup cohorts  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Bar-chart Data | Easy | Python | Direct |
| Q2 | Monthly Delivered Revenue | Easy | SQL | Direct |
| Q3 | Histogram Buckets | Easy | Python | Data-based |
| Q4 | Month-over-Month Growth | Medium | SQL | Situation-based |
| Q5 | Cumulative Sign-ups Line | Medium | Python | Indirect |
| Q6 | Signup Cohorts | Hard | SQL | Tricky |
| Q7 | Index to 100 | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Bar-chart Data

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `bar_data(df)` that returns revenue (`price × units`) per category as a Series sorted **highest first** —
ready for `bar_data(df).plot(kind='bar')`. (Plot it yourself in your notebook.)

**Starter code:**

```python
import pandas as pd
sales = pd.DataFrame({
    "category": ["Electronics", "Home", "Electronics", "Stationery", "Home"],
    "price":    [799, 1299, 2499, 249, 349],
    "units":    [6, 4, 4, 15, 12],
})
```

**Examples:**

```python
>>> bar_data(sales)
category
Electronics    14790
Home            9384
Stationery      3735
```

---

### Q2. Monthly Delivered Revenue

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return each month (`YYYY-MM`) with the revenue from **delivered** orders as `revenue`, in month order.

**Expected output:**

| month | revenue |
|---|---|
| 2025-01 | 4844 |
| 2025-02 | 4192 |
| 2025-03 | 6481 |
| 2025-04 | 7990 |
| 2025-05 | 4043 |
| 2025-06 | 6393 |

---

### Q3. Histogram Buckets

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `age_buckets(ages)` that returns how many ages fall into the bins 18–25, 25–35, 35–45 and 45–60, using
`np.histogram`. (Each bin includes its left edge; the last bin also includes 60.)

**Examples:**

```python
>>> age_buckets([19, 22, 25, 31, 34, 35, 41, 44, 52, 60, 23])
[3, 3, 3, 2]
```

---

### Q4. Month-over-Month Growth

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Leadership asks: *how fast is delivered revenue growing each month?* Return `month`, `revenue`, `prev_revenue` and
`mom_growth_pct` ((revenue − prev) ÷ prev × 100, rounded to 1 decimal).

**Expected output:**

| month | revenue | prev_revenue | mom_growth_pct |
|---|---|---|---|
| 2025-01 | 4844 | NULL | NULL |
| 2025-02 | 4192 | 4844 | -13.5 |
| 2025-03 | 6481 | 4192 | 54.6 |
| 2025-04 | 7990 | 6481 | 23.3 |
| 2025-05 | 4043 | 7990 | -49.4 |
| 2025-06 | 6393 | 4043 | 58.1 |

---

### Q5. Cumulative Sign-ups Line

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

The board deck needs a line chart of **total customers to date** at the end of each month.
Write `cumulative_signups(dates)` that returns a Series indexed by month (`YYYY-MM`) with the running total.

**Examples:**

```python
>>> cumulative_signups(['2025-01-05', '2025-01-12', '2025-02-03', '2025-02-14', '2025-03-01', '2025-03-09', '2025-03-20', '2025-05-05'])
2025-01    2
2025-02    4
2025-03    7
2025-05    8
```

---

### Q6. Signup Cohorts

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

For each signup month, return `signup_month`, `customers` (how many signed up) and `ordered_within_30d`
(how many placed their **first** order within 30 days of signing up). Months where nobody converted must still appear.

**Expected output:**

| signup_month | customers | ordered_within_30d |
|---|---|---|
| 2025-01 | 2 | 2 |
| 2025-02 | 2 | 2 |
| 2025-03 | 3 | 3 |
| 2025-04 | 2 | 1 |
| 2025-05 | 2 | 1 |
| 2025-06 | 1 | 0 |

---

### Q7. Index to 100

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Two KPIs live on very different scales (revenue in lakhs, app ratings around 4). Plotting them on one axis hides the
rating trend. Write `index_100(df)` that rescales **every column** so its first value is 100, rounded to 1 decimal.

**Starter code:**

```python
import pandas as pd
kpis = pd.DataFrame({"revenue": [250000, 275000, 260000, 310000], "rating": [4.0, 4.1, 4.3, 4.2]},
                    index=["Jan", "Feb", "Mar", "Apr"])
```

**Examples:**

```python
>>> index_100(kpis)
     revenue  rating
Jan    100.0   100.0
Feb    110.0   102.5
Mar    104.0   107.5
Apr    124.0   105.0
```

