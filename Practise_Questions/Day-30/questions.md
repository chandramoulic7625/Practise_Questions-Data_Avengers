# Day-30 — Capstone: End-to-End Analysis

**Python topic:** pandas analysis pipeline and insight writing  
**SQL topic:** Business KPIs: RFM, repeat purchase rate  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Headline KPIs | Easy | SQL | Direct |
| Q2 | Load and Total | Easy | Python | Data-based |
| Q3 | Revenue by Month | Easy | Python | Data-based |
| Q4 | RFM Table | Medium | SQL | Situation-based |
| Q5 | Segment the Customers | Medium | Python | Situation-based |
| Q6 | Repeat Purchase Rate | Hard | SQL | Tricky |
| Q7 | Write the Insight | Hard | Python | Situation-based |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Headline KPIs

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return, in one row, the number of delivered orders as `delivered_orders` and their total revenue as `delivered_revenue`.

**Expected output:**

| delivered_orders | delivered_revenue |
|---|---|
| 15 | 33943 |

---

### Q2. Load and Total

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Load the starter `records` into a DataFrame and write `total_revenue(records)` that returns total revenue (`qty × price`).

**Starter code:**

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]
```

**Examples:**

```python
>>> total_revenue(records)
11430
```

---

### Q3. Revenue by Month

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Using the same `records`, write `monthly_revenue(records)` that returns revenue per month (`YYYY-MM`) as a Series.

**Starter code:**

```python
import pandas as pd
records = [
    {"order_id": 1, "customer": "Asha",   "date": "2025-04-03", "category": "Electronics", "qty": 2, "price": 799},
    {"order_id": 2, "customer": "Ben",    "date": "2025-04-15", "category": "Home",        "qty": 1, "price": 1299},
    {"order_id": 3, "customer": "Asha",   "date": "2025-05-02", "category": "Stationery",  "qty": 10, "price": 49},
    {"order_id": 4, "customer": "Chirag", "date": "2025-05-20", "category": "Electronics", "qty": 1, "price": 2499},
    {"order_id": 5, "customer": "Diya",   "date": "2025-05-28", "category": "Home",        "qty": 3, "price": 349},
    {"order_id": 6, "customer": "Ben",    "date": "2025-06-04", "category": "Electronics", "qty": 2, "price": 1599},
    {"order_id": 7, "customer": "Asha",   "date": "2025-06-18", "category": "Home",        "qty": 1, "price": 1299},
]
```

**Examples:**

```python
>>> monthly_revenue(records)
month
2025-04    2897
2025-05    4036
2025-06    4497
```

---

### Q4. RFM Table

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Build an RFM table for customers with delivered orders, as of **2025-06-30**:
- `recency_days` — days since their last delivered order
- `frequency` — number of delivered orders
- `monetary` — delivered revenue

Order by `monetary` descending.

**Expected output:**

| customer_id | recency_days | frequency | monetary |
|---|---|---|---|
| 1 | 33 | 4 | 7988 |
| 2 | 71 | 2 | 5697 |
| 3 | 5 | 1 | 3798 |
| 10 | 20 | 2 | 3592 |
| 6 | 100 | 1 | 2788 |
| 7 | 86 | 1 | 2698 |
| 4 | 130 | 1 | 2195 |
| 8 | 79 | 1 | 2094 |
| 9 | 27 | 1 | 1799 |
| 5 | 114 | 1 | 1294 |

---

### Q5. Segment the Customers

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Given an RFM DataFrame, write `segment(rfm)` that adds a `segment` column:
- `Champion` — recency ≤ 30 days **and** frequency ≥ 2
- `At risk` — recency > 90 days
- `Regular` — everyone else

Return the DataFrame.

**Starter code:**

```python
import pandas as pd
rfm = pd.DataFrame({
    "customer_id":  [1, 2, 10, 5, 9],
    "recency_days": [33, 71, 20, 114, 27],
    "frequency":    [4, 2, 2, 1, 1],
    "monetary":     [7988, 5697, 3592, 1294, 1799],
})
```

**Examples:**

```python
>>> segment(rfm)
   customer_id  recency_days  frequency  monetary   segment
0            1            33          4      7988   Regular
1            2            71          2      5697   Regular
2           10            20          2      3592  Champion
3            5           114          1      1294   At risk
4            9            27          1      1799   Regular
```

---

### Q6. Repeat Purchase Rate

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Among customers with **at least one delivered order**, what percentage have **two or more** delivered orders?
Return `customers`, `repeat_customers` and `repeat_rate_pct` (1 decimal).

**Expected output:**

| customers | repeat_customers | repeat_rate_pct |
|---|---|---|
| 10 | 3 | 30.0 |

---

### Q7. Write the Insight

**Level:** 🔴 Hard · **Language:** Python · **Type:** Situation-based

Analysis is only useful when it is communicated. Write `insight(monthly)` where `monthly` is `{month: revenue}` (in order).
Return a one-line string in exactly this format:

`Best growth: <month> (+<pct>% vs <previous month>). Total: ₹<total with commas>.`

where `<pct>` is the largest month-over-month growth rounded to 1 decimal.

**Examples:**

```python
>>> insight({'2025-04': 2897, '2025-05': 4036, '2025-06': 4497})
'Best growth: 2025-05 (+39.3% vs 2025-04). Total: ₹11,430.'
>>> insight({'Jan': 100000, 'Feb': 90000, 'Mar': 135000, 'Apr': 150000})
'Best growth: Mar (+50.0% vs Feb). Total: ₹475,000.'
```

