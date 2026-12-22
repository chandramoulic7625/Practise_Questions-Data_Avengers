# Day-20 — Merging & LAG / LEAD

**Python topic:** concat, merge (inner / left / indicator)  
**SQL topic:** LAG, LEAD, day-over-day change  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Stack Two Months | Easy | Python | Direct |
| Q2 | Previous Day Revenue | Easy | SQL | Direct |
| Q3 | Attach Customer Names | Easy | Python | Data-based |
| Q4 | Orphan Orders | Medium | Python | Situation-based |
| Q5 | Koramangala Daily Change | Medium | SQL | Indirect |
| Q6 | Gap Between Orders | Hard | SQL | Tricky |
| Q7 | The Exploding Merge | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Stack Two Months

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 2888 – Reshape Data: Concatenate

Write `stack(jan, feb)` that stacks the two DataFrames vertically with a fresh 0..n-1 index.

**Starter code:**

```python
import pandas as pd
jan = pd.DataFrame({"month": ["Jan", "Jan"], "store": ["A", "B"], "revenue": [120, 90]})
feb = pd.DataFrame({"month": ["Feb", "Feb"], "store": ["A", "B"], "revenue": [135, 80]})
```

**Examples:**

```python
>>> stack(jan, feb)
  month store  revenue
0   Jan     A      120
1   Jan     B       90
2   Feb     A      135
3   Feb     B       80
```

---

### Q2. Previous Day Revenue

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

For the **Andheri** store, return `sale_date`, `revenue` and the previous day's revenue as `prev_revenue` using `LAG()`.

**Expected output:**

| sale_date | revenue | prev_revenue |
|---|---|---|
| 2025-06-01 | 12000 | NULL |
| 2025-06-02 | 15000 | 12000 |
| 2025-06-03 | 11000 | 15000 |
| 2025-06-04 | 18000 | 11000 |
| 2025-06-05 | 17500 | 18000 |
| 2025-06-06 | 21000 | 17500 |
| 2025-06-07 | 9000 | 21000 |
| 2025-06-08 | 16000 | 9000 |

---

### Q3. Attach Customer Names

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `with_names(orders, customers)` that adds each customer's `name` to the orders (inner merge on `customer_id`),
keeping the orders' row order.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3], "customer_id": [10, 20, 10], "amount": [500, 300, 700]})
customers = pd.DataFrame({"customer_id": [10, 20], "name": ["Asha", "Ben"]})
```

**Examples:**

```python
>>> with_names(orders, customers)
   order_id  customer_id  amount  name
0         1           10     500  Asha
1         2           20     300   Ben
2         3           10     700  Asha
```

---

### Q4. Orphan Orders

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Some orders reference customers that are missing from the customer master. Write `orphans(orders, customers)`
that returns the `order_id`s of those orders, using a left merge with `indicator=True`.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "customer_id": [10, 99, 20, 77]})
customers = pd.DataFrame({"customer_id": [10, 20, 30], "name": ["Asha", "Ben", "Chirag"]})
```

**Examples:**

```python
>>> orphans(orders, customers)
[2, 4]
```

---

### Q5. Koramangala Daily Change

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

The Koramangala manager wants to see how revenue moved each day. Return `sale_date`, `revenue` and `change`
(today's revenue minus the previous day's). The first day should show NULL.

**Expected output:**

| sale_date | revenue | change |
|---|---|---|
| 2025-06-01 | 9000 | NULL |
| 2025-06-02 | 9500 | 500 |
| 2025-06-03 | 14000 | 4500 |
| 2025-06-04 | 13000 | -1000 |
| 2025-06-05 | 13000 | 0 |
| 2025-06-06 | 20000 | 7000 |
| 2025-06-07 | 22000 | 2000 |
| 2025-06-08 | 8000 | -14000 |

---

### Q6. Gap Between Orders

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

For customers with more than one order, return `customer_id`, `order_date` and `days_since_prev` — the number of days since
that customer's previous order. Exclude each customer's first order. Order by `customer_id`, `order_date`.

**Expected output:**

| customer_id | order_date | days_since_prev |
|---|---|---|
| 1 | 2025-02-02 | 23 |
| 1 | 2025-03-15 | 41 |
| 1 | 2025-05-28 | 74 |
| 2 | 2025-03-05 | 49 |
| 2 | 2025-04-20 | 46 |
| 3 | 2025-06-25 | 135 |
| 4 | 2025-04-01 | 40 |
| 5 | 2025-05-15 | 68 |
| 6 | 2025-06-18 | 88 |
| 10 | 2025-06-10 | 31 |

---

### Q7. The Exploding Merge

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Merging `orders` with `promotions` on `product` unexpectedly multiplies the rows, because a product appears more than
once on **both** sides. Write `explode_check(orders, promotions)` that returns
`(rows_after_naive_merge, rows_after_fix)` where the fix keeps only the **latest** promotion per product before merging.

**Starter code:**

```python
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "product": ["mug", "mug", "pen", "lamp"]})
promotions = pd.DataFrame({
    "product": ["mug", "mug", "pen", "pen", "pen"],
    "start":   ["2025-01-01", "2025-03-01", "2025-01-15", "2025-02-01", "2025-04-01"],
    "discount": [5, 10, 5, 8, 12],
})
```

**Examples:**

```python
>>> explode_check(orders, promotions)
(7, 3)
```

