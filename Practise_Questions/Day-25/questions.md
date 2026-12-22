# Day-25 — Correlation & Funnel Analytics

**Python topic:** Correlation, conversion rates, Simpson's paradox  
**SQL topic:** Funnel and conversion metrics in SQL  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Ad Spend vs Sales | Easy | Python | Direct |
| Q2 | Users per Funnel Step | Easy | SQL | Direct |
| Q3 | Purchases per Day | Easy | SQL | Data-based |
| Q4 | One-row Funnel | Medium | SQL | Situation-based |
| Q5 | Which Channel Converts Better? | Medium | Python | Indirect |
| Q6 | Cart Abandoners | Hard | SQL | Tricky |
| Q7 | The Paradox in the A/B Test | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Ad Spend vs Sales

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `correlation(x, y)` that returns the Pearson correlation between two lists, rounded to 3 decimals (use NumPy).

**Examples:**

```python
>>> correlation([10, 20, 30, 40, 50], [25, 41, 62, 79, 105])
0.997
>>> correlation([1, 2, 3, 4], [8, 6, 4, 2])
-1.0
```

---

### Q2. Users per Funnel Step

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return each `event_type` with the number of **distinct users** who did it as `users`, highest first.

**Expected output:**

| event_type | users |
|---|---|
| visit | 10 |
| add_to_cart | 7 |
| checkout | 5 |
| purchase | 3 |

---

### Q3. Purchases per Day

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

Return each `event_date` that had at least one purchase, with the number of purchases as `purchases`.

**Expected output:**

| event_date | purchases |
|---|---|
| 2025-06-01 | 1 |
| 2025-06-03 | 1 |
| 2025-06-05 | 1 |

---

### Q4. One-row Funnel

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

The growth team wants the whole funnel in **one row**: distinct users who `visited`, `carted`, `checked_out`,
`purchased`, and `visit_to_purchase_pct` (purchased ÷ visited × 100, rounded to 1 decimal).

**Expected output:**

| visited | carted | checked_out | purchased | visit_to_purchase_pct |
|---|---|---|---|---|
| 10 | 7 | 5 | 3 | 30.0 |

---

### Q5. Which Channel Converts Better?

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect

Each session row has a `channel` and a `converted` flag (1/0). Write `conversion(df)` that returns the conversion
rate **in percent** per channel, rounded to 1 decimal, highest first.

**Starter code:**

```python
import pandas as pd
sessions = pd.DataFrame({
    "channel":   ["ads", "seo", "ads", "email", "seo", "ads", "email", "seo", "ads", "email"],
    "converted": [0, 1, 1, 1, 0, 0, 1, 1, 0, 0],
})
```

**Examples:**

```python
>>> conversion(sessions)
channel
email    66.7
seo      66.7
ads      25.0
```

---

### Q6. Cart Abandoners

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return the `user_id` of users who **added something to the cart but never purchased** (on any date).

**Expected output:**

| user_id |
|---|
| 2 |
| 3 |
| 7 |
| 10 |

---

### Q7. The Paradox in the A/B Test

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Design A and design B were tested on mobile and desktop users. Write `ab_rates(df)` that returns a dictionary:
`{'A': {'mobile': %, 'desktop': %, 'overall': %}, 'B': {...}}` (conversion %, 1 decimal).

Which design wins in each segment, and which wins overall? How can both be true, and which design would you ship?

**Starter code:**

```python
import pandas as pd
test = pd.DataFrame({
    "design":    ["A", "A", "B", "B"],
    "segment":   ["mobile", "desktop", "mobile", "desktop"],
    "users":     [87, 263, 270, 80],
    "converted": [81, 192, 234, 55],
})
```

**Examples:**

```python
>>> ab_rates(test)
{'A': {'mobile': 93.1, 'desktop': 73.0, 'overall': 78.0}, 'B': {'mobile': 86.7, 'desktop': 68.8, 'overall': 82.6}}
```

