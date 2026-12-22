# Day-05 — Tuples, Sets & Aggregates

**Python topic:** Tuples, sets, set operations  
**SQL topic:** COUNT, SUM, AVG, MIN, MAX  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Customers in Both Campaigns | Easy | Python | Direct |
| Q2 | Order Counts | Easy | SQL | Direct |
| Q3 | Price Summary | Easy | SQL | Data-based |
| Q4 | Coupon Used Twice? | Medium | Python | Indirect |
| Q5 | Line-item Revenue | Medium | SQL | Situation-based |
| Q6 | Top Products from Raw Sales | Hard | Python | Data-based |
| Q7 | Two Averages of Salary | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Customers in Both Campaigns

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `common_customers(campaign_a, campaign_b)` that returns a **sorted list** of customer IDs present in both lists.

**Examples:**

```python
>>> common_customers([5, 1, 9, 3], [3, 7, 9, 9])
[3, 9]
>>> common_customers([1], [2])
[]
```

---

### Q2. Order Counts

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return the total number of orders as `total_orders` and the number of different customers who ordered as `unique_customers`.

**Expected output:**

| total_orders | unique_customers |
|---|---|
| 20 | 10 |

---

### Q3. Price Summary

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

Return the `min_price`, `max_price` and `avg_price` (rounded to 2 decimals) of all products.

**Expected output:**

| min_price | max_price | avg_price |
|---|---|---|
| 99 | 2499 | 944.0 |

---

### Q4. Coupon Used Twice?

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect · **Practice link:** LeetCode 217 – Contains Duplicate

Each time a coupon is redeemed, the customer ID is logged. Write `has_repeat(customer_ids)` that returns
`True` if any customer redeemed more than once, otherwise `False`. Try to solve it in one line.

**Examples:**

```python
>>> has_repeat([4, 8, 15, 4])
True
>>> has_repeat([1, 2, 3])
False
```

---

### Q5. Line-item Revenue

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

Finance wants two numbers from `order_items`:
- `total_revenue` — the sum of `quantity × unit_price` over all lines
- `avg_line_value` — the average of `quantity × unit_price` per line, rounded to 2 decimals

**Expected output:**

| total_revenue | avg_line_value |
|---|---|
| 42036 | 1401.2 |

---

### Q6. Top Products from Raw Sales

**Level:** 🔴 Hard · **Language:** Python · **Type:** Data-based

Sales are logged as `(product, quantity)` tuples and the same product can appear many times.
Write `top_products(sales, k)` that returns the top `k` products as a list of `(product, total_quantity)` tuples,
sorted by total quantity (highest first); break ties alphabetically by product name.

**Examples:**

```python
>>> top_products([('mug', 2), ('pen', 5), ('mug', 4), ('lamp', 1), ('pen', 1), ('hub', 6)], 3)
[('hub', 6), ('mug', 6), ('pen', 6)]
```

---

### Q7. Two Averages of Salary

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

Return two averages of employee salary, both rounded to 2 decimals:
- `avg_ignoring_nulls` — the normal average
- `avg_null_as_zero` — the average if a missing salary were treated as 0

Explain why they differ.

**Expected output:**

| avg_ignoring_nulls | avg_null_as_zero |
|---|---|
| 110666.67 | 102153.85 |

