# Day-24 — Descriptive Statistics & SQL Cleaning

**Python topic:** mean / median / mode, percentiles, IQR and z-score outliers  
**SQL topic:** TRIM, LOWER, CAST, integer division, duplicate removal  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Centre of the Data | Easy | Python | Direct |
| Q2 | Clean Contact View | Easy | SQL | Direct |
| Q3 | 90th Percentile Delivery Time | Easy | Python | Data-based |
| Q4 | IQR Outliers | Medium | Python | Situation-based |
| Q5 | The Integer Division Trap | Medium | SQL | Indirect |
| Q6 | Which Standard Deviation? | Hard | Python | Tricky |
| Q7 | Duplicate Logins to Delete | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Centre of the Data

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `centre_stats(values)` that returns `(mean, median, mode)` with the mean rounded to 2 decimals.
Use the `statistics` module.

**Examples:**

```python
>>> centre_stats([3, 5, 5, 8, 9, 40])
(11.67, 6.5, 5)
```

---

### Q2. Clean Contact View

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `customer_id`, `city` with spaces trimmed and `email` in lower case for customers who have an email.
Order by `customer_id`.

**Expected output:**

| customer_id | city | email |
|---|---|---|
| 1 | Mumbai | aarav@gmail.com |
| 2 | Delhi | diya.sharma@yahoo.com |
| 4 | Mumbai | isha@gmail.com |
| 5 | Kolkata | rohan.das@outlook.com |
| 6 | Chennai | meera@gmail.com |
| 7 | Bengaluru | arjun.nair@gmail |
| 8 | Delhi | sara@yahoo.com |
| 10 | Delhi | neha.gupta@gmail.com |
| 11 | Pune | aditya@gmail.com |
| 12 | Hyderabad | pooja@gmail.com |

---

### Q3. 90th Percentile Delivery Time

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `p90(minutes)` that returns the 90th percentile of delivery times (in minutes) using NumPy, rounded to 1 decimal.

**Examples:**

```python
>>> p90([22, 25, 31, 28, 35, 40, 26, 90, 33, 29])
45.0
```

---

### Q4. IQR Outliers

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Ops wants to flag unusual delivery times. Using the IQR rule (outlier if below Q1 − 1.5·IQR or above Q3 + 1.5·IQR,
with NumPy's default percentiles), write `iqr_outliers(values)` that returns the outliers in their original order.

**Examples:**

```python
>>> iqr_outliers([22, 25, 31, 28, 35, 40, 26, 90, 33, 29, 2])
[90, 2]
```

---

### Q5. The Integer Division Trap

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

A dashboard shows **average units per order line** as a whole number, but finance's spreadsheet has decimals.
Return `avg_units_dashboard` computed as `SUM(quantity) / COUNT(*)` and `avg_units_correct` rounded to 2 decimals.
Why do they differ?

**Expected output:**

| avg_units_dashboard | avg_units_correct |
|---|---|
| 2 | 2.13 |

---

### Q6. Which Standard Deviation?

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

pandas and NumPy give **different** standard deviations for the same data by default.
Write `std_check(values)` that returns `(pandas_std, numpy_std, outliers)`:
- both std values rounded to 2 decimals
- `outliers` = values whose z-score, using the **population** std (NumPy default), is greater than 2 in absolute value

**Examples:**

```python
>>> std_check([10, 12, 11, 13, 12, 11, 30, 12])
(6.58, 6.15, [30])
```

---

### Q7. Duplicate Logins to Delete

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 196 – Delete Duplicate Emails

`user_logins` should have at most one row per user per day. Return the `login_id`s that must be **deleted** so that
only the row with the smallest `login_id` survives for each (user, day). Write it as a SELECT.

**Expected output:**

| login_id |
|---|
| 14 |

