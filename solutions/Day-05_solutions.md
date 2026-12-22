# Day-05 — Solutions

Questions: [../Practise_Questions/Day-05/questions.md](../Practise_Questions/Day-05/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Customers in Both Campaigns

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def common_customers(campaign_a, campaign_b):
    return sorted(set(campaign_a) & set(campaign_b))
```

**Verified output:**

```python
>>> common_customers([5, 1, 9, 3], [3, 7, 9, 9])
[3, 9]
>>> common_customers([1], [2])
[]
```

---

### Q2. Order Counts

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT COUNT(*) AS total_orders,
       COUNT(DISTINCT customer_id) AS unique_customers
FROM orders;
```

**Output:**

| total_orders | unique_customers |
|---|---|
| 20 | 10 |

---

### Q3. Price Summary

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

```sql
SELECT MIN(price) AS min_price,
       MAX(price) AS max_price,
       ROUND(AVG(price), 2) AS avg_price
FROM products;
```

**Output:**

| min_price | max_price | avg_price |
|---|---|---|
| 99 | 2499 | 944.0 |

---

### Q4. Coupon Used Twice?

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect · **Practice link:** LeetCode 217 – Contains Duplicate

```python
def has_repeat(customer_ids):
    return len(set(customer_ids)) != len(customer_ids)
```

**Verified output:**

```python
>>> has_repeat([4, 8, 15, 4])
True
>>> has_repeat([1, 2, 3])
False
```

---

### Q5. Line-item Revenue

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT SUM(quantity * unit_price) AS total_revenue,
       ROUND(AVG(quantity * unit_price), 2) AS avg_line_value
FROM order_items;
```

**Output:**

| total_revenue | avg_line_value |
|---|---|
| 42036 | 1401.2 |

---

### Q6. Top Products from Raw Sales

**Level:** 🔴 Hard · **Language:** Python · **Type:** Data-based

```python
def top_products(sales, k):
    totals = {}
    for product, qty in sales:
        totals[product] = totals.get(product, 0) + qty
    ranked = sorted(totals.items(), key=lambda t: (-t[1], t[0]))
    return ranked[:k]
```

**Verified output:**

```python
>>> top_products([('mug', 2), ('pen', 5), ('mug', 4), ('lamp', 1), ('pen', 1), ('hub', 6)], 3)
[('hub', 6), ('mug', 6), ('pen', 6)]
```

---

### Q7. Two Averages of Salary

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

```sql
SELECT ROUND(AVG(salary), 2) AS avg_ignoring_nulls,
       ROUND(SUM(salary) * 1.0 / COUNT(*), 2) AS avg_null_as_zero
FROM employees;
```

**Output:**

| avg_ignoring_nulls | avg_null_as_zero |
|---|---|
| 110666.67 | 102153.85 |

> 💡 AVG() skips NULLs, so it divides by 12; COUNT(*) divides by all 13 rows.

