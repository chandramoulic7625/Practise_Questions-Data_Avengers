# Day-05 — Answers

Questions: [Practise_Questions/Day-05/questions.md](../../Practise_Questions/Day-05/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Customers in Both Campaigns

**Level:** 🟢 Easy · **Type:** Direct

```python
# customer_ids reached by two email campaigns
diwali_campaign = [5, 1, 9, 3]
newyear_campaign = [3, 7, 9, 9]

# Two small campaigns with no overlap
test_a, test_b = [1], [2]

def common_customers(campaign_a, campaign_b):
    return sorted(set(campaign_a) & set(campaign_b))

print(common_customers(diwali_campaign, newyear_campaign))
print(common_customers(test_a, test_b))
```

**Verified output:**

```text
[3, 9]
[]
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Coupon Used Twice?

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 217 – Contains Duplicate

```python
# customer_id behind each order 1001-1020 (orders table)
coupon_log = [1, 2, 1, 3, 4, 2, 5, 1, 6, 4, 7, 8, 2, 10, 5, 1, 9, 10, 6, 3]

# Coupon log for a brand-new store
new_store_log = [11, 12, 3]

def has_repeat(customer_ids):
    return len(set(customer_ids)) != len(customer_ids)

print(has_repeat(coupon_log))
print(has_repeat(new_store_log))
```

**Verified output:**

```text
True
False
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Top Products from Raw Sales

**Level:** 🔴 Hard · **Type:** Data-based

```python
# (product_name, quantity) for every line of orders 1001-1008 (order_items + products tables)
sales = [
    ("Wireless Mouse", 2), ("Notebook Pack", 3), ("Mechanical Keyboard", 1),
    ("Desk Lamp", 1), ("Coffee Mug", 2), ("Laptop Stand", 1),
    ("USB-C Hub", 1), ("Gel Pen Set", 4), ("Coffee Mug", 2),
    ("Wireless Mouse", 1), ("Sticky Notes", 5), ("Mechanical Keyboard", 1),
]

def top_products(sales, k):
    totals = {}
    for product, qty in sales:
        totals[product] = totals.get(product, 0) + qty
    ranked = sorted(totals.items(), key=lambda t: (-t[1], t[0]))
    return ranked[:k]

for product, total in top_products(sales, 3):
    print(product, total)
```

**Verified output:**

```text
Sticky Notes 5
Coffee Mug 4
Gel Pen Set 4
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Order Counts

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Price Summary

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Line-item Revenue

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`order_items`](../../datasets/csv/AvengerMart_Order_Items.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Two Averages of Salary

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`employees`](../../datasets/csv/AvengerMart_Employees.csv)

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

