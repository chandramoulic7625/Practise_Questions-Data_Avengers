# Day-28 — Feature Engineering & Pivoting in SQL

**Python topic:** One-hot / ordinal encoding, binning, train–test leakage  
**SQL topic:** Conditional aggregation, building feature tables, pivoting  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | One-hot Encode | Easy | Python | Direct |
| Q2 | Active vs Inactive per Category | Easy | SQL | Direct |
| Q3 | Age Groups | Easy | Python | Data-based |
| Q4 | Customer Feature Table | Medium | SQL | Situation-based |
| Q5 | Encode T-shirt Sizes | Medium | Python | Indirect |
| Q6 | Category × Month Revenue Grid | Hard | SQL | Tricky |
| Q7 | Scale Without Leaking | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. One-hot Encode

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `one_hot(df)` that one-hot encodes the `channel` column with `pd.get_dummies`, producing 0/1 integers.

**Starter code:**

```python
import pandas as pd
sessions = pd.DataFrame({"session": [1, 2, 3, 4], "channel": ["app", "web", "app", "email"]})
```

**Examples:**

```python
>>> one_hot(sessions)
   session  channel_app  channel_email  channel_web
0        1            1              0            0
1        2            0              0            1
2        3            1              0            0
3        4            0              1            0
```

---

### Q2. Active vs Inactive per Category

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return each `category` with `active_products` and `inactive_products` in one row per category.

**Expected output:**

| category | active_products | inactive_products |
|---|---|---|
| Electronics | 4 | 0 |
| Home | 2 | 1 |
| Stationery | 3 | 0 |

---

### Q3. Age Groups

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `age_groups(ages)` that bins ages into `'18-24'`, `'25-34'`, `'35-44'`, `'45+'` with `pd.cut` and returns the labels as a list.

**Examples:**

```python
>>> age_groups([18, 24, 25, 34, 35, 44, 45, 70])
['18-24', '18-24', '25-34', '25-34', '35-44', '35-44', '45+', '45+']
```

---

### Q4. Customer Feature Table

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

The data science team needs one row per customer **who has ordered**, with features: `total_orders`,
`delivered_orders`, `has_cancelled` (1 if any order was cancelled, else 0) and `last_order_date`. Order by `customer_id`.

**Expected output:**

| customer_id | total_orders | delivered_orders | has_cancelled | last_order_date |
|---|---|---|---|---|
| 1 | 4 | 4 | 0 | 2025-05-28 |
| 2 | 3 | 2 | 0 | 2025-04-20 |
| 3 | 2 | 1 | 1 | 2025-06-25 |
| 4 | 2 | 1 | 0 | 2025-04-01 |
| 5 | 2 | 1 | 1 | 2025-05-15 |
| 6 | 2 | 1 | 0 | 2025-06-18 |
| 7 | 1 | 1 | 0 | 2025-04-05 |
| 8 | 1 | 1 | 0 | 2025-04-12 |
| 9 | 1 | 1 | 0 | 2025-06-03 |
| 10 | 2 | 2 | 0 | 2025-06-10 |

---

### Q5. Encode T-shirt Sizes

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

Sizes have a natural order: S < M < L < XL. Write `encode_sizes(sizes)` that maps them to 1, 2, 3, 4 and any
unknown size to −1. Return a list of ints. Why is one-hot encoding a poorer choice here?

**Examples:**

```python
>>> encode_sizes(['M', 'S', 'XL', 'XXL', 'L', None])
[2, 1, 4, -1, 3, -1]
```

---

### Q6. Category × Month Revenue Grid

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1179 – Reformat Department Table

Build a report with one row per `category` and one column per month — `jan_rev` … `jun_rev` — holding **delivered**
revenue (0 where none). Use conditional aggregation, not six queries.

**Expected output:**

| category | jan_rev | feb_rev | mar_rev | apr_rev | may_rev | jun_rev |
|---|---|---|---|---|---|---|
| Electronics | 4097 | 1599 | 3198 | 5896 | 3248 | 4298 |
| Home | 0 | 1997 | 0 | 2094 | 0 | 1648 |
| Stationery | 747 | 596 | 3283 | 0 | 795 | 447 |

---

### Q7. Scale Without Leaking

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

A model is trained on `train` and evaluated on `test`. A teammate standardises each set with **its own** mean and std.
Write `scale_test(train, test)` that standardises the test values correctly — using the **train** mean and
population std — and returns them rounded to 2 decimals. Why is the teammate's approach a form of data leakage?

**Examples:**

```python
>>> scale_test([10, 12, 14, 16, 18], [11, 20, 9])
[-1.06, 2.12, -1.77]
```

