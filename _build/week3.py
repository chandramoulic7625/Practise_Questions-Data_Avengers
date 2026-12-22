from qbank import day, P, S

# ============================ DAY 15 ============================
day(15, "NumPy Arrays & Subqueries",
    "NumPy arrays, indexing, boolean masks", "Subqueries in WHERE (scalar, IN)", [
P("Easy", "Direct", "Array Shape and Mean",
"""
Write `summary(temps)` that converts a list of temperatures to a NumPy array and returns a tuple
`(shape, mean)` with the mean rounded to 2 decimals (as a Python float).
""",
"""
import numpy as np

def summary(temps):
    arr = np.array(temps)
    return arr.shape, round(float(arr.mean()), 2)
""",
["summary([31.5, 33.0, 29.8, 35.2])"]),

S("Easy", "Direct", "Above-average Products",
"""
Return `product_name` and `price` of products priced **above the average product price**, highest first.
""",
"""
SELECT product_name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
"""),

P("Easy", "Data-based", "Students Above 75",
"""
Write `above(scores, cutoff)` that returns a NumPy array of the scores strictly greater than `cutoff`, using a boolean mask.
""",
"""
import numpy as np

def above(scores, cutoff):
    arr = np.array(scores)
    return arr[arr > cutoff]
""",
["above([88, 72, 95, 60, 76], 75)"]),

S("Medium", "Indirect", "Customers with a Cancellation",
"""
Return the `name` of customers who have **at least one cancelled order**. Use a subquery with `IN` (no JOIN).
""",
"""
SELECT name
FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'cancelled')
ORDER BY name;
"""),

P("Medium", "Situation-based", "Min–Max Scaling",
"""
Before feeding prices to a model, they must be scaled to the 0–1 range: `(x − min) / (max − min)`.
Write `min_max_scale(values)` that returns the scaled NumPy array rounded to 2 decimals. Do not use a loop.
""",
"""
import numpy as np

def min_max_scale(values):
    arr = np.array(values, dtype=float)
    return np.round((arr - arr.min()) / (arr.max() - arr.min()), 2)
""",
["min_max_scale([799, 2499, 1599, 249, 149])"]),

S("Hard", "Tricky", "Top Earner per Department",
"""
Return `department_name`, `name` and `salary` of the **highest-paid employee in each department**, ordered by department.
Use a subquery (no window functions).
""",
"""
SELECT d.department_name, e.name, e.salary
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE e.salary = (SELECT MAX(salary) FROM employees e2
                  WHERE e2.department_id = e.department_id)
ORDER BY d.department_name;
""", ref="LeetCode 184 – Department Highest Salary"),

P("Hard", "Tricky", "Copy, Not View",
"""
Write `clip_negatives(arr)` that returns a **new** array where negative values are replaced by 0 —
**without changing the original array**. Return `(new_array, original_array)` to prove the original is untouched.

Hint: slicing a NumPy array gives a *view*, not a copy.
""",
"""
import numpy as np

def clip_negatives(arr):
    new = arr.copy()
    new[new < 0] = 0
    return new, arr
""",
["clip_negatives(np.array([5, -2, 7, -9, 0]))"]),
])

# ============================ DAY 16 ============================
day(16, "NumPy Operations & Advanced Subqueries",
    "Vectorised maths, reshape, broadcasting, argmax", "Subqueries in FROM, correlated subqueries, EXISTS / NOT EXISTS", [
P("Easy", "Direct", "Vectorised Revenue",
"""
Write `total_revenue(prices, quantities)` that multiplies the two arrays element-wise and returns the total as an int.
No loops.
""",
"""
import numpy as np

def total_revenue(prices, quantities):
    return int((np.array(prices) * np.array(quantities)).sum())
""",
["total_revenue([799, 249, 1299], [2, 3, 1])"]),

S("Easy", "Direct", "Average Orders per Buyer",
"""
Among customers who placed at least one order, what is the **average number of orders per customer**?
Return it as `avg_orders` (rounded to 2 decimals) using a subquery in `FROM`.
""",
"""
SELECT ROUND(AVG(order_count), 2) AS avg_orders
FROM (SELECT customer_id, COUNT(*) AS order_count
      FROM orders
      GROUP BY customer_id) t;
"""),

P("Easy", "Data-based", "Quarterly Totals",
"""
Twelve monthly sales figures are given in order. Write `quarterly(monthly)` that reshapes them into a 4×3 array
(one row per quarter) and returns the quarterly totals as a list.
""",
"""
import numpy as np

def quarterly(monthly):
    return np.array(monthly).reshape(4, 3).sum(axis=1).tolist()
""",
["quarterly([10, 12, 9, 14, 15, 13, 20, 18, 22, 11, 9, 30])"]),

S("Medium", "Situation-based", "Above-average Spenders",
"""
Marketing wants customers whose total spend (all orders, all statuses) is **above the average total spend per customer**.
Return `customer_id` and `total_spend`, highest first.
""",
"""
WITH spend AS (
    SELECT o.customer_id, SUM(oi.quantity * oi.unit_price) AS total_spend
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id
)
SELECT customer_id, total_spend
FROM spend
WHERE total_spend > (SELECT AVG(total_spend) FROM spend)
ORDER BY total_spend DESC;
""", note="You can also write the derived table twice instead of a CTE — CTEs are formally covered on Day 17."),

P("Medium", "Indirect", "Centre the Columns",
"""
Each row of a matrix is a store and each column is a product. Write `centre(matrix)` that subtracts each
**column's mean** from that column (so every column averages 0) using broadcasting. Round to 2 decimals.
""",
"""
import numpy as np

def centre(matrix):
    m = np.array(matrix, dtype=float)
    return np.round(m - m.mean(axis=0), 2)
""",
["centre([[10, 200], [20, 400], [30, 600]])"]),

S("Hard", "Tricky", "The NOT IN Trap",
"""
A colleague wrote this to find departments with no employees, and it returns **nothing**:

```sql
SELECT department_name FROM departments
WHERE department_id NOT IN (SELECT department_id FROM employees);
```

Explain why, and write a version that correctly returns the empty department(s) using `NOT EXISTS`.
""",
"""
SELECT d.department_name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e
                  WHERE e.department_id = d.department_id);
""", note="Ayesha's department_id is NULL. `x NOT IN (..., NULL)` is never true, so the whole filter fails. NOT EXISTS is NULL-safe."),

P("Hard", "Tricky", "Best Day per Store",
"""
`sales` is a 2-D array: one row per store, one column per day. Write `best_days(sales)` that returns, for each store,
the **day number (1-based)** with the highest sales. If there is a tie, the earliest day wins.
""",
"""
import numpy as np

def best_days(sales):
    return (np.argmax(np.array(sales), axis=1) + 1).tolist()
""",
["best_days([[120, 150, 110, 180], [90, 140, 140, 130]])"]),
])

# ============================ DAY 17 ============================
day(17, "pandas Basics & CTEs",
    "DataFrame creation, selection with loc, nlargest", "Common Table Expressions (WITH)", [
P("Easy", "Direct", "DataFrame Size",
"""
Write `df_size(data)` that builds a DataFrame from a dictionary of lists and returns `[rows, columns]`.
""",
"""
import pandas as pd

def df_size(data):
    df = pd.DataFrame(data)
    return list(df.shape)
""",
["df_size({'player_id': [1, 2, 3], 'name': ['A', 'B', 'C'], 'age': [21, 25, 30]})"],
ref="LeetCode 2878 – Get the Size of a DataFrame"),

P("Easy", "Data-based", "Select Delhi Customers",
"""
Using the starter DataFrame, write `delhi(df)` that returns only the `name` and `age` columns for customers from Delhi.
""",
"""
def delhi(df):
    return df.loc[df["city"] == "Delhi", ["name", "age"]]
""",
["delhi(customers)"],
given="""
import pandas as pd
customers = pd.DataFrame({
    "name": ["Asha", "Ben", "Chirag", "Diya"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
    "age":  [28, 35, 41, 23],
})
""", ref="LeetCode 2880 – Select Data"),

S("Easy", "Direct", "Big Orders with a CTE",
"""
Using a CTE that first calculates each order's total, return `order_id` and `order_total` for orders whose total
is **above 3000**, ordered by `order_id`.
""",
"""
WITH order_totals AS (
    SELECT order_id, SUM(quantity * unit_price) AS order_total
    FROM order_items
    GROUP BY order_id
)
SELECT order_id, order_total
FROM order_totals
WHERE order_total > 3000
ORDER BY order_id;
"""),

P("Medium", "Situation-based", "Top Earners",
"""
HR wants the 3 highest-paid employees. Write `top_earners(df, n=3)` that returns the `name` and `salary` columns of
the `n` highest salaries, highest first, with the index reset.
""",
"""
def top_earners(df, n=3):
    return df.nlargest(n, "salary")[["name", "salary"]].reset_index(drop=True)
""",
["top_earners(staff)"],
given="""
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "HR", "Sales"],
    "salary": [92000, 61000, 120000, 58000, 99000],
})
"""),

S("Medium", "Indirect", "Customer Tiers",
"""
Customers are tiered on total spend across all their orders: `Gold` (5000 or more), `Silver` (2000–4999), `Bronze` (below 2000).
Return each `tier` with the number of customers as `customers`, ordered by `customers` descending.
""",
"""
WITH spend AS (
    SELECT o.customer_id, SUM(oi.quantity * oi.unit_price) AS total
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id
)
SELECT CASE WHEN total >= 5000 THEN 'Gold'
            WHEN total >= 2000 THEN 'Silver'
            ELSE 'Bronze' END AS tier,
       COUNT(*) AS customers
FROM spend
GROUP BY tier
ORDER BY customers DESC, tier;
"""),

P("Hard", "Tricky", "Price Hike the Right Way",
"""
Increase the price of every **Electronics** product by 10% (rounded to the nearest integer) and return the updated DataFrame.

Many people write `df[df['category'] == 'Electronics']['price'] = ...` — explain why that does not change `df`,
and use `.loc` instead. Work on a copy so the original is not modified.
""",
"""
def hike(df):
    out = df.copy()
    mask = out["category"] == "Electronics"
    out.loc[mask, "price"] = (out.loc[mask, "price"] * 1.10).round().astype(int)
    return out
""",
["hike(products)"],
given="""
import pandas as pd
products = pd.DataFrame({
    "product":  ["Mouse", "Notebook", "Hub", "Lamp"],
    "category": ["Electronics", "Stationery", "Electronics", "Home"],
    "price":    [799, 249, 1599, 1299],
})
"""),

S("Hard", "Tricky", "New Customers per Month",
"""
A *new customer* in a month is someone whose **first ever order** was placed in that month.
Using CTEs, return `month` (`YYYY-MM`) and `new_customers`, in month order.
""",
"""
WITH first_orders AS (
    SELECT customer_id, MIN(order_date) AS first_order
    FROM orders
    GROUP BY customer_id
)
SELECT SUBSTR(first_order, 1, 7) AS month,
       COUNT(*) AS new_customers
FROM first_orders
GROUP BY SUBSTR(first_order, 1, 7)
ORDER BY month;
"""),
])

# ============================ DAY 18 ============================
day(18, "Data Cleaning & Dates",
    "pandas cleaning: duplicates, missing values, types, strings", "Date filters and date arithmetic", [
P("Easy", "Direct", "Drop Duplicate Emails",
"""
Write `unique_emails(df)` that removes rows with a duplicate `email`, keeping the **first** occurrence.
""",
"""
def unique_emails(df):
    return df.drop_duplicates(subset="email", keep="first")
""",
["unique_emails(users)"],
given="""
import pandas as pd
users = pd.DataFrame({
    "id":    [1, 2, 3, 4],
    "name":  ["Asha", "Ben", "Asha K", "Chirag"],
    "email": ["asha@x.com", "ben@x.com", "asha@x.com", "chirag@x.com"],
})
""", ref="LeetCode 2882 – Drop Duplicate Rows"),

P("Easy", "Data-based", "Fill Missing Quantity",
"""
Write `fill_qty(df)` that replaces missing values in the `quantity` column with 0 and makes the column integer.
""",
"""
def fill_qty(df):
    out = df.copy()
    out["quantity"] = out["quantity"].fillna(0).astype(int)
    return out
""",
["fill_qty(stock)"],
given="""
import pandas as pd
import numpy as np
stock = pd.DataFrame({"item": ["mug", "pen", "lamp"], "quantity": [12, np.nan, 3]})
""", ref="LeetCode 2887 – Fill Missing Data"),

S("Easy", "Direct", "March Orders",
"""
Return `order_id` and `order_date` of every order placed in **March 2025**, without using `LIKE` or `SUBSTR`.
""",
"""
SELECT order_id, order_date
FROM orders
WHERE order_date >= '2025-03-01' AND order_date < '2025-04-01'
ORDER BY order_date;
""", note="The half-open range (>= first day, < first day of next month) is safe for any month length and for timestamps."),

P("Medium", "Situation-based", "Clean the Price List",
"""
A supplier sent prices like `'₹1,299'` and names with stray spaces and mixed case.
Write `clean(df)` that:
1. strips spaces and converts `product` to Title Case
2. converts `price` to a number (remove `₹` and `,`)

Return the cleaned DataFrame.
""",
"""
def clean(df):
    out = df.copy()
    out["product"] = out["product"].str.strip().str.title()
    out["price"] = out["price"].str.replace("₹", "", regex=False).str.replace(",", "", regex=False).astype(float)
    return out
""",
["clean(raw)"],
given="""
import pandas as pd
raw = pd.DataFrame({
    "product": ["  desk LAMP", "usb-c hub ", "Coffee mug"],
    "price":   ["₹1,299", "₹1,599", "₹349"],
})
"""),

S("Medium", "Indirect", "Days to First Purchase",
"""
How quickly do customers buy after signing up? For every customer who ordered, return `name` and
`days_to_first_order` (days between `signup_date` and their first order), fastest first.
""",
"""
SELECT c.name,
       CAST(JULIANDAY(MIN(o.order_date)) - JULIANDAY(c.signup_date) AS INT) AS days_to_first_order
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name, c.signup_date
ORDER BY days_to_first_order, c.name;
""", note="SQLite: JULIANDAY(); MySQL: DATEDIFF(MIN(o.order_date), c.signup_date); PostgreSQL: MIN(o.order_date)::date - c.signup_date::date."),

P("Hard", "Tricky", "Selective dropna",
"""
Write `prepare(df)` that:
- drops rows where `amount` is missing (but **keeps** rows where only `coupon` is missing)
- converts `amount` to int

Return `(rows_left, amount_dtype_as_string)`.
""",
"""
def prepare(df):
    out = df.dropna(subset=["amount"]).copy()
    out["amount"] = out["amount"].astype(int)
    return len(out), str(out["amount"].dtype)
""",
["prepare(payments)"],
given="""
import pandas as pd
import numpy as np
payments = pd.DataFrame({
    "id":     [1, 2, 3, 4, 5],
    "amount": [500, np.nan, 1200, 300, np.nan],
    "coupon": ["NEW10", None, None, "FEST", "FEST"],
})
"""),

S("Hard", "Tricky", "Rising Sales Days",
"""
For the **Andheri** store, return the `sale_date` and `revenue` of every day on which revenue was **higher than on the
previous calendar day**. Use a self join on the date (no window functions).
""",
"""
SELECT t.sale_date, t.revenue
FROM daily_sales t
JOIN daily_sales y
  ON y.store = t.store
 AND y.sale_date = DATE(t.sale_date, '-1 day')
WHERE t.store = 'Andheri'
  AND t.revenue > y.revenue
ORDER BY t.sale_date;
""", ref="LeetCode 197 – Rising Temperature",
note="MySQL: DATE_SUB(t.sale_date, INTERVAL 1 DAY); PostgreSQL: t.sale_date::date - 1."),
])

# ============================ DAY 19 ============================
day(19, "groupby & Ranking Windows",
    "groupby, agg, value_counts, transform", "ROW_NUMBER, RANK, DENSE_RANK", [
P("Easy", "Direct", "Sales per Region",
"""
Write `region_sales(df)` that returns total `sales` per `region` as a Series, highest first.
""",
"""
def region_sales(df):
    return df.groupby("region")["sales"].sum().sort_values(ascending=False)
""",
["region_sales(sales)"],
given="""
import pandas as pd
sales = pd.DataFrame({
    "region": ["North", "South", "North", "East", "South", "East"],
    "sales":  [1200, 800, 450, 1500, 300, 200],
})
"""),

S("Easy", "Direct", "Price Rank",
"""
Return `product_name`, `price` and `price_rank` (1 = most expensive) using `RANK()`.
""",
"""
SELECT product_name, price,
       RANK() OVER (ORDER BY price DESC) AS price_rank
FROM products
ORDER BY price_rank;
"""),

P("Easy", "Data-based", "Order Status Counts",
"""
Write `status_counts(df)` that returns how many orders are in each `status` using `value_counts()`.
""",
"""
def status_counts(df):
    return df["status"].value_counts()
""",
["status_counts(orders)"],
given="""
import pandas as pd
orders = pd.DataFrame({"order_id": range(1, 8),
                       "status": ["delivered", "pending", "delivered", "cancelled", "delivered", "pending", "delivered"]})
"""),

S("Medium", "Situation-based", "Latest Order per Customer",
"""
The CRM tool needs each customer's **most recent order**. Return `customer_id`, `order_id` and `order_date`,
ordered by `customer_id`. Use `ROW_NUMBER()`.
""",
"""
WITH ranked AS (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
)
SELECT customer_id, order_id, order_date
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
"""),

P("Medium", "Indirect", "Category Report Card",
"""
For each `category`, the buyer wants: number of products, average price (2 decimals) and the highest price.
Write `report(df)` using **named aggregation** so the columns are called `products`, `avg_price` and `max_price`.
""",
"""
def report(df):
    out = df.groupby("category").agg(
        products=("price", "count"),
        avg_price=("price", "mean"),
        max_price=("price", "max"),
    )
    out["avg_price"] = out["avg_price"].round(2)
    return out
""",
["report(catalogue)"],
given="""
import pandas as pd
catalogue = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
})
"""),

S("Hard", "Tricky", "Three Ranking Functions",
"""
For employees with a known salary, return `name`, `salary`, and three columns computed with salary descending:
`row_num` (ROW_NUMBER), `rnk` (RANK) and `dense_rnk` (DENSE_RANK). Order by salary descending, then name.

Look at the two employees with 120000 — what does each function do with the tie, and what happens to the next rank?
""",
"""
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC, name) AS row_num,
       RANK()       OVER (ORDER BY salary DESC)       AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC)       AS dense_rnk
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC, name;
"""),

P("Hard", "Tricky", "Share of Department Payroll",
"""
Write `payroll_share(df)` that adds a column `share_pct` — each employee's salary as a percentage of their
department's total salary, rounded to 1 decimal. The DataFrame must keep **all original rows** (hint: `transform`).
""",
"""
def payroll_share(df):
    out = df.copy()
    dept_total = out.groupby("dept")["salary"].transform("sum")
    out["share_pct"] = (out["salary"] / dept_total * 100).round(1)
    return out
""",
["payroll_share(staff)"],
given="""
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya", "Esha"],
    "dept":   ["Data", "Sales", "Data", "Data", "Sales"],
    "salary": [90000, 60000, 60000, 50000, 40000],
})
"""),
])

# ============================ DAY 20 ============================
day(20, "Merging & LAG / LEAD",
    "concat, merge (inner / left / indicator)", "LAG, LEAD, day-over-day change", [
P("Easy", "Direct", "Stack Two Months",
"""
Write `stack(jan, feb)` that stacks the two DataFrames vertically with a fresh 0..n-1 index.
""",
"""
import pandas as pd

def stack(jan, feb):
    return pd.concat([jan, feb], ignore_index=True)
""",
["stack(jan, feb)"],
given="""
import pandas as pd
jan = pd.DataFrame({"month": ["Jan", "Jan"], "store": ["A", "B"], "revenue": [120, 90]})
feb = pd.DataFrame({"month": ["Feb", "Feb"], "store": ["A", "B"], "revenue": [135, 80]})
""", ref="LeetCode 2888 – Reshape Data: Concatenate"),

S("Easy", "Direct", "Previous Day Revenue",
"""
For the **Andheri** store, return `sale_date`, `revenue` and the previous day's revenue as `prev_revenue` using `LAG()`.
""",
"""
SELECT sale_date, revenue,
       LAG(revenue) OVER (ORDER BY sale_date) AS prev_revenue
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
"""),

P("Easy", "Data-based", "Attach Customer Names",
"""
Write `with_names(orders, customers)` that adds each customer's `name` to the orders (inner merge on `customer_id`),
keeping the orders' row order.
""",
"""
def with_names(orders, customers):
    return orders.merge(customers, on="customer_id", how="inner")
""",
["with_names(orders, customers)"],
given="""
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3], "customer_id": [10, 20, 10], "amount": [500, 300, 700]})
customers = pd.DataFrame({"customer_id": [10, 20], "name": ["Asha", "Ben"]})
"""),

P("Medium", "Situation-based", "Orphan Orders",
"""
Some orders reference customers that are missing from the customer master. Write `orphans(orders, customers)`
that returns the `order_id`s of those orders, using a left merge with `indicator=True`.
""",
"""
def orphans(orders, customers):
    m = orders.merge(customers, on="customer_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "left_only", "order_id"].tolist()
""",
["orphans(orders, customers)"],
given="""
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "customer_id": [10, 99, 20, 77]})
customers = pd.DataFrame({"customer_id": [10, 20, 30], "name": ["Asha", "Ben", "Chirag"]})
"""),

S("Medium", "Indirect", "Koramangala Daily Change",
"""
The Koramangala manager wants to see how revenue moved each day. Return `sale_date`, `revenue` and `change`
(today's revenue minus the previous day's). The first day should show NULL.
""",
"""
SELECT sale_date, revenue,
       revenue - LAG(revenue) OVER (ORDER BY sale_date) AS change
FROM daily_sales
WHERE store = 'Koramangala'
ORDER BY sale_date;
"""),

S("Hard", "Tricky", "Gap Between Orders",
"""
For customers with more than one order, return `customer_id`, `order_date` and `days_since_prev` — the number of days since
that customer's previous order. Exclude each customer's first order. Order by `customer_id`, `order_date`.
""",
"""
WITH gaps AS (
    SELECT customer_id, order_date,
           JULIANDAY(order_date)
             - JULIANDAY(LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)) AS gap
    FROM orders
)
SELECT customer_id, order_date, CAST(gap AS INT) AS days_since_prev
FROM gaps
WHERE gap IS NOT NULL
ORDER BY customer_id, order_date;
""", note="You cannot filter on a window function in WHERE of the same SELECT — wrap it in a CTE or subquery first."),

P("Hard", "Tricky", "The Exploding Merge",
"""
Merging `orders` with `promotions` on `product` unexpectedly multiplies the rows, because a product appears more than
once on **both** sides. Write `explode_check(orders, promotions)` that returns
`(rows_after_naive_merge, rows_after_fix)` where the fix keeps only the **latest** promotion per product before merging.
""",
"""
def explode_check(orders, promotions):
    naive = orders.merge(promotions, on="product")
    latest = promotions.sort_values("start").drop_duplicates("product", keep="last")
    fixed = orders.merge(latest, on="product")
    return len(naive), len(fixed)
""",
["explode_check(orders, promotions)"],
given="""
import pandas as pd
orders = pd.DataFrame({"order_id": [1, 2, 3, 4], "product": ["mug", "mug", "pen", "lamp"]})
promotions = pd.DataFrame({
    "product": ["mug", "mug", "pen", "pen", "pen"],
    "start":   ["2025-01-01", "2025-03-01", "2025-01-15", "2025-02-01", "2025-04-01"],
    "discount": [5, 10, 5, 8, 12],
})
"""),
])

# ============================ DAY 21 ============================
day(21, "Week 3 Revision",
    "Mixed: NumPy, pandas cleaning / groupby / merge", "Mixed: subqueries, CTEs, windows", [
P("Easy", "Direct", "Sort by Two Columns",
"""
Write `sort_staff(df)` that sorts by `dept` A→Z and, within a department, by `salary` high→low.
""",
"""
def sort_staff(df):
    return df.sort_values(["dept", "salary"], ascending=[True, False])
""",
["sort_staff(staff)"],
given="""
import pandas as pd
staff = pd.DataFrame({
    "name":   ["Asha", "Ben", "Chirag", "Diya"],
    "dept":   ["Sales", "Data", "Sales", "Data"],
    "salary": [60000, 90000, 75000, 85000],
})
"""),

S("Easy", "Direct", "Most Expensive per Category",
"""
Return each `category` with its highest product price as `max_price`, ordered by category.
""",
"""
SELECT category, MAX(price) AS max_price
FROM products
GROUP BY category
ORDER BY category;
"""),

P("Easy", "Data-based", "Share Above Target",
"""
Write `pct_above(values, target)` that returns the percentage of values that are **at least** `target`,
rounded to 1 decimal, using NumPy (hint: the mean of a boolean array).
""",
"""
import numpy as np

def pct_above(values, target):
    return round(float((np.array(values) >= target).mean() * 100), 1)
""",
["pct_above([12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000], 15000)"]),

S("Medium", "Situation-based", "Top 2 Earners per Department",
"""
Return `department_name`, `name` and `salary` of the **top 2 distinct salaries in each department**
(if two people share a salary, both appear). Order by department, then salary descending.
""",
"""
WITH ranked AS (
    SELECT e.name, e.salary, d.department_name,
           DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN departments d ON e.department_id = d.department_id
    WHERE e.salary IS NOT NULL
)
SELECT department_name, name, salary
FROM ranked
WHERE rnk <= 2
ORDER BY department_name, salary DESC, name;
""", ref="Similar to LeetCode 185 – Department Top Three Salaries"),

P("Medium", "Data-based", "Fill with Group Average",
"""
Write `fill_group_mean(df)` that fills missing `rating` values with the **average rating of the same category**
(rounded to 1 decimal).
""",
"""
def fill_group_mean(df):
    out = df.copy()
    group_mean = out.groupby("category")["rating"].transform("mean").round(1)
    out["rating"] = out["rating"].fillna(group_mean)
    return out
""",
["fill_group_mean(reviews)"],
given="""
import pandas as pd
import numpy as np
reviews = pd.DataFrame({
    "product":  ["Mouse", "Hub", "Keyboard", "Mug", "Lamp", "Bottle"],
    "category": ["Electronics", "Electronics", "Electronics", "Home", "Home", "Home"],
    "rating":   [4.5, np.nan, 4.0, 3.5, np.nan, 4.2],
})
"""),

S("Hard", "Tricky", "Three Days in a Row",
"""
Return the `user_id` of users who logged in on **at least 3 consecutive calendar days**.
Note that a user may have duplicate login rows on the same day.
""",
"""
WITH days AS (
    SELECT DISTINCT user_id, login_date FROM user_logins
),
seq AS (
    SELECT user_id, login_date,
           LEAD(login_date, 1) OVER (PARTITION BY user_id ORDER BY login_date) AS next1,
           LEAD(login_date, 2) OVER (PARTITION BY user_id ORDER BY login_date) AS next2
    FROM days
)
SELECT DISTINCT user_id
FROM seq
WHERE next1 = DATE(login_date, '+1 day')
  AND next2 = DATE(login_date, '+2 day')
ORDER BY user_id;
""", ref="Similar to LeetCode 180 – Consecutive Numbers",
note="Remove duplicate (user, day) rows first — otherwise a repeated day sits between two real consecutive days and breaks the LEAD comparison."),

P("Hard", "Tricky", "Best Seller in Each Category",
"""
Write `best_sellers(df)` that returns, for each category, the product with the highest revenue (`price × units`)
and that revenue. Return a DataFrame with columns `category`, `product`, `revenue`, sorted by category.
""",
"""
def best_sellers(df):
    out = df.assign(revenue=df["price"] * df["units"])
    idx = out.groupby("category")["revenue"].idxmax()
    return out.loc[idx, ["category", "product", "revenue"]].sort_values("category").reset_index(drop=True)
""",
["best_sellers(sales)"],
given="""
import pandas as pd
sales = pd.DataFrame({
    "product":  ["Mouse", "Keyboard", "Hub", "Notebook", "Pen", "Lamp", "Mug"],
    "category": ["Electronics", "Electronics", "Electronics", "Stationery", "Stationery", "Home", "Home"],
    "price":    [799, 2499, 1599, 249, 149, 1299, 349],
    "units":    [6, 4, 3, 15, 9, 4, 12],
})
"""),
])
