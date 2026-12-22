from qbank import day, P, S

# ============================ DAY 22 ============================
day(22, "Reshaping & Running Totals",
    "melt, pivot, pivot_table, np.select", "Running totals and moving averages (window frames)", [
P("Easy", "Direct", "Wide to Long",
"""
Quarterly sales are stored wide (one column per quarter). Write `to_long(df)` that melts them into columns
`product`, `quarter`, `sales`.
""",
"""
def to_long(df):
    return df.melt(id_vars="product", var_name="quarter", value_name="sales")
""",
["to_long(report)"],
given="""
import pandas as pd
report = pd.DataFrame({"product": ["Mouse", "Lamp"], "quarter_1": [120, 40], "quarter_2": [135, 55], "quarter_3": [90, 70]})
""", ref="LeetCode 2890 – Reshape Data: Melt"),

S("Easy", "Direct", "Running Revenue Total",
"""
For the **Andheri** store, return `sale_date`, `revenue` and `running_total` (cumulative revenue up to that day).
""",
"""
SELECT sale_date, revenue,
       SUM(revenue) OVER (ORDER BY sale_date) AS running_total
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
"""),

P("Easy", "Data-based", "Long to Wide",
"""
Write `to_wide(df)` that pivots the temperature log so there is one row per `month` and one column per `city`.
""",
"""
def to_wide(df):
    return df.pivot(index="month", columns="city", values="temperature")
""",
["to_wide(weather)"],
given="""
import pandas as pd
weather = pd.DataFrame({
    "city":  ["Delhi", "Delhi", "Mumbai", "Mumbai"],
    "month": ["Jan", "Feb", "Jan", "Feb"],
    "temperature": [14, 18, 24, 25],
})
""", ref="LeetCode 2889 – Reshape Data: Pivot"),

S("Medium", "Situation-based", "3-Day Moving Average",
"""
Daily revenue is noisy. For **Andheri**, return `sale_date`, `revenue` and `moving_avg_3d` — the average of the
current day and the two previous days (fewer days at the start), rounded to 2 decimals.
""",
"""
SELECT sale_date, revenue,
       ROUND(AVG(revenue) OVER (ORDER BY sale_date
                                ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3d
FROM daily_sales
WHERE store = 'Andheri'
ORDER BY sale_date;
"""),

P("Medium", "Indirect", "Channel × Status Matrix",
"""
Ops wants a grid with order channels as rows, statuses as columns and the number of orders in each cell (0 where none).
Write `status_grid(df)` using `pivot_table`.
""",
"""
def status_grid(df):
    return df.pivot_table(index="channel", columns="status", values="order_id",
                          aggfunc="count", fill_value=0)
""",
["status_grid(orders)"],
given="""
import pandas as pd
orders = pd.DataFrame({
    "order_id": range(1, 9),
    "channel":  ["app", "web", "app", "web", "app", "app", "web", "app"],
    "status":   ["delivered", "delivered", "cancelled", "returned", "delivered", "pending", "delivered", "delivered"],
})
"""),

S("Hard", "Tricky", "Company-wide 3-Day Trend",
"""
Combine both stores into one daily total, then return `sale_date`, `total_revenue`, `sum_3d` and `avg_3d`
(rounded to 2 decimals) over the current and previous two days — but **only from the first date that has a full
3 days of history**.
""",
"""
WITH daily AS (
    SELECT sale_date, SUM(revenue) AS total_revenue
    FROM daily_sales
    GROUP BY sale_date
),
win AS (
    SELECT sale_date, total_revenue,
           SUM(total_revenue) OVER w AS sum_3d,
           AVG(total_revenue) OVER w AS avg_3d,
           COUNT(*)           OVER w AS days_in_window
    FROM daily
    WINDOW w AS (ORDER BY sale_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
)
SELECT sale_date, total_revenue, sum_3d, ROUND(avg_3d, 2) AS avg_3d
FROM win
WHERE days_in_window = 3
ORDER BY sale_date;
""", ref="Similar to LeetCode 1321 – Restaurant Growth",
note="Aggregate the two stores first; a window over the raw table would mix rows from both stores. The named WINDOW clause works in SQLite, MySQL 8 and PostgreSQL."),

P("Hard", "Tricky", "Vectorised Shipping Class",
"""
Classify each parcel without `apply` or loops:
- `Heavy` if weight > 20 kg
- `Express` if distance < 50 km (and not heavy)
- `Standard` otherwise

Write `ship_class(df)` that returns the classes as a list, using `np.select`. Why is this faster than `df.apply(..., axis=1)`?
""",
"""
import numpy as np

def ship_class(df):
    conditions = [df["weight"] > 20, df["distance"] < 50]
    return np.select(conditions, ["Heavy", "Express"], default="Standard").tolist()
""",
["ship_class(parcels)"],
given="""
import pandas as pd
parcels = pd.DataFrame({"weight": [2, 25, 8, 30, 1], "distance": [20, 10, 300, 600, 49]})
"""),
])

# ============================ DAY 23 ============================
day(23, "Dates in pandas & Set Operations",
    "to_datetime, .dt accessor, date differences, resample", "UNION, UNION ALL, INTERSECT", [
P("Easy", "Direct", "Month Names",
"""
Write `month_names(dates)` that converts a list of `'YYYY-MM-DD'` strings to datetimes and returns their month names.
""",
"""
import pandas as pd

def month_names(dates):
    return pd.to_datetime(pd.Series(dates)).dt.month_name().tolist()
""",
["month_names(['2025-01-15', '2025-06-03', '2025-12-31'])"]),

S("Easy", "Direct", "Every City We Touch",
"""
Return a single list of every city where we have a customer **or** an employee, without duplicates and
without stray spaces, in alphabetical order.
""",
"""
SELECT TRIM(city) AS city FROM customers
UNION
SELECT TRIM(city) FROM employees
ORDER BY city;
"""),

P("Easy", "Data-based", "Delivery Days",
"""
Write `delivery_days(df)` that adds a `days_taken` column = delivered date − order date (in whole days).
""",
"""
import pandas as pd

def delivery_days(df):
    out = df.copy()
    out["days_taken"] = (pd.to_datetime(out["delivered"]) - pd.to_datetime(out["ordered"])).dt.days
    return out
""",
["delivery_days(shipments)"],
given="""
import pandas as pd
shipments = pd.DataFrame({
    "order_id":  [1, 2, 3],
    "ordered":   ["2025-06-01", "2025-06-03", "2025-06-28"],
    "delivered": ["2025-06-04", "2025-06-04", "2025-07-02"],
})
"""),

S("Medium", "Indirect", "Cities with Customers and Staff",
"""
Where do we have **both** customers and employees? Return those cities (trimmed), alphabetically.
""",
"""
SELECT TRIM(city) AS city FROM customers
INTERSECT
SELECT TRIM(city) FROM employees
ORDER BY city;
""", note="INTERSECT needs MySQL 8.0.31+. Older MySQL: use `WHERE TRIM(city) IN (SELECT TRIM(city) FROM employees)` with DISTINCT."),

P("Medium", "Situation-based", "Weekly Revenue",
"""
Write `weekly(df)` that turns daily revenue into **weekly totals** (weeks ending on Sunday) using `resample`.
""",
"""
import pandas as pd

def weekly(df):
    s = df.set_index(pd.to_datetime(df["date"]))["revenue"]
    return s.resample("W-SUN").sum()
""",
["weekly(daily)"],
given="""
import pandas as pd
daily = pd.DataFrame({
    "date": pd.date_range("2025-06-02", periods=14, freq="D").strftime("%Y-%m-%d"),
    "revenue": [100, 120, 90, 150, 170, 210, 80, 110, 130, 95, 160, 180, 220, 90],
})
"""),

S("Hard", "Tricky", "UNION vs UNION ALL",
"""
In **one** query, return `union_all_rows` — the number of city rows when customers' and employees' cities are combined
with `UNION ALL` — and `union_rows` — the number when combined with `UNION` (cities trimmed in both cases).
Explain the difference.
""",
"""
SELECT
  (SELECT COUNT(*) FROM (SELECT TRIM(city) AS c FROM customers
                         UNION ALL
                         SELECT TRIM(city) FROM employees) a) AS union_all_rows,
  (SELECT COUNT(*) FROM (SELECT TRIM(city) AS c FROM customers
                         UNION
                         SELECT TRIM(city) FROM employees) u) AS union_rows;
""", note="UNION ALL keeps every row (12 + 13); UNION removes duplicates, which also costs a sort/hash step."),

P("Hard", "Tricky", "Broken Login Habits",
"""
Write `gap_users(df)` that returns the sorted list of users who, between two consecutive login days, had a gap of
**more than 1 day**. The log contains duplicate rows.
""",
"""
import pandas as pd

def gap_users(df):
    d = df.drop_duplicates().copy()
    d["date"] = pd.to_datetime(d["date"])
    d = d.sort_values(["user", "date"])
    d["gap"] = d.groupby("user")["date"].diff().dt.days
    return sorted(d.loc[d["gap"] > 1, "user"].unique().tolist())
""",
["gap_users(logins)"],
given="""
import pandas as pd
logins = pd.DataFrame({
    "user": [1, 1, 1, 1, 2, 2, 3, 3, 3, 3],
    "date": ["2025-06-01", "2025-06-02", "2025-06-02", "2025-06-05",
             "2025-06-01", "2025-06-02", "2025-06-03", "2025-06-01", "2025-06-06", "2025-06-02"],
})
"""),
])

# ============================ DAY 24 ============================
day(24, "Descriptive Statistics & SQL Cleaning",
    "mean / median / mode, percentiles, IQR and z-score outliers", "TRIM, LOWER, CAST, integer division, duplicate removal", [
P("Easy", "Direct", "Centre of the Data",
"""
Write `centre_stats(values)` that returns `(mean, median, mode)` with the mean rounded to 2 decimals.
Use the `statistics` module.
""",
"""
import statistics as st

def centre_stats(values):
    return round(st.mean(values), 2), st.median(values), st.mode(values)
""",
["centre_stats([3, 5, 5, 8, 9, 40])"]),

S("Easy", "Direct", "Clean Contact View",
"""
Return `customer_id`, `city` with spaces trimmed and `email` in lower case for customers who have an email.
Order by `customer_id`.
""",
"""
SELECT customer_id, TRIM(city) AS city, LOWER(email) AS email
FROM customers
WHERE email IS NOT NULL
ORDER BY customer_id;
"""),

P("Easy", "Data-based", "90th Percentile Delivery Time",
"""
Write `p90(minutes)` that returns the 90th percentile of delivery times (in minutes) using NumPy, rounded to 1 decimal.
""",
"""
import numpy as np

def p90(minutes):
    return round(float(np.percentile(minutes, 90)), 1)
""",
["p90([22, 25, 31, 28, 35, 40, 26, 90, 33, 29])"]),

P("Medium", "Situation-based", "IQR Outliers",
"""
Ops wants to flag unusual delivery times. Using the IQR rule (outlier if below Q1 − 1.5·IQR or above Q3 + 1.5·IQR,
with NumPy's default percentiles), write `iqr_outliers(values)` that returns the outliers in their original order.
""",
"""
import numpy as np

def iqr_outliers(values):
    q1, q3 = np.percentile(values, [25, 75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return [v for v in values if v < lo or v > hi]
""",
["iqr_outliers([22, 25, 31, 28, 35, 40, 26, 90, 33, 29, 2])"]),

S("Medium", "Indirect", "The Integer Division Trap",
"""
A dashboard shows **average units per order line** as a whole number, but finance's spreadsheet has decimals.
Return `avg_units_dashboard` computed as `SUM(quantity) / COUNT(*)` and `avg_units_correct` rounded to 2 decimals.
Why do they differ?
""",
"""
SELECT SUM(quantity) / COUNT(*)                AS avg_units_dashboard,
       ROUND(SUM(quantity) * 1.0 / COUNT(*), 2) AS avg_units_correct
FROM order_items;
""", note="In SQLite and PostgreSQL, integer ÷ integer is integer division. Multiply by 1.0 (or CAST) first. MySQL's `/` already returns a decimal."),

P("Hard", "Tricky", "Which Standard Deviation?",
"""
pandas and NumPy give **different** standard deviations for the same data by default.
Write `std_check(values)` that returns `(pandas_std, numpy_std, outliers)`:
- both std values rounded to 2 decimals
- `outliers` = values whose z-score, using the **population** std (NumPy default), is greater than 2 in absolute value
""",
"""
import numpy as np
import pandas as pd

def std_check(values):
    s = pd.Series(values)
    pandas_std = round(float(s.std()), 2)          # ddof=1 (sample)
    numpy_std = round(float(np.std(values)), 2)    # ddof=0 (population)
    z = (s - s.mean()) / np.std(values)
    return pandas_std, numpy_std, s[z.abs() > 2].tolist()
""",
["std_check([10, 12, 11, 13, 12, 11, 30, 12])"]),

S("Hard", "Tricky", "Duplicate Logins to Delete",
"""
`user_logins` should have at most one row per user per day. Return the `login_id`s that must be **deleted** so that
only the row with the smallest `login_id` survives for each (user, day). Write it as a SELECT.
""",
"""
SELECT login_id
FROM (SELECT login_id,
             ROW_NUMBER() OVER (PARTITION BY user_id, login_date ORDER BY login_id) AS rn
      FROM user_logins) t
WHERE rn > 1;
""", ref="Similar to LeetCode 196 – Delete Duplicate Emails"),
])

# ============================ DAY 25 ============================
day(25, "Correlation & Funnel Analytics",
    "Correlation, conversion rates, Simpson's paradox", "Funnel and conversion metrics in SQL", [
P("Easy", "Direct", "Ad Spend vs Sales",
"""
Write `correlation(x, y)` that returns the Pearson correlation between two lists, rounded to 3 decimals (use NumPy).
""",
"""
import numpy as np

def correlation(x, y):
    return round(float(np.corrcoef(x, y)[0, 1]), 3)
""",
["correlation([10, 20, 30, 40, 50], [25, 41, 62, 79, 105])", "correlation([1, 2, 3, 4], [8, 6, 4, 2])"]),

S("Easy", "Direct", "Users per Funnel Step",
"""
Return each `event_type` with the number of **distinct users** who did it as `users`, highest first.
""",
"""
SELECT event_type, COUNT(DISTINCT user_id) AS users
FROM web_events
GROUP BY event_type
ORDER BY users DESC;
"""),

S("Easy", "Data-based", "Purchases per Day",
"""
Return each `event_date` that had at least one purchase, with the number of purchases as `purchases`.
""",
"""
SELECT event_date, COUNT(*) AS purchases
FROM web_events
WHERE event_type = 'purchase'
GROUP BY event_date
ORDER BY event_date;
"""),

S("Medium", "Situation-based", "One-row Funnel",
"""
The growth team wants the whole funnel in **one row**: distinct users who `visited`, `carted`, `checked_out`,
`purchased`, and `visit_to_purchase_pct` (purchased ÷ visited × 100, rounded to 1 decimal).
""",
"""
SELECT COUNT(DISTINCT CASE WHEN event_type = 'visit'       THEN user_id END) AS visited,
       COUNT(DISTINCT CASE WHEN event_type = 'add_to_cart' THEN user_id END) AS carted,
       COUNT(DISTINCT CASE WHEN event_type = 'checkout'    THEN user_id END) AS checked_out,
       COUNT(DISTINCT CASE WHEN event_type = 'purchase'    THEN user_id END) AS purchased,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN event_type = 'purchase' THEN user_id END)
                   / COUNT(DISTINCT CASE WHEN event_type = 'visit' THEN user_id END), 1) AS visit_to_purchase_pct
FROM web_events;
"""),

P("Medium", "Indirect", "Which Channel Converts Better?",
"""
Each session row has a `channel` and a `converted` flag (1/0). Write `conversion(df)` that returns the conversion
rate **in percent** per channel, rounded to 1 decimal, highest first.
""",
"""
def conversion(df):
    return (df.groupby("channel")["converted"].mean() * 100).round(1).sort_values(ascending=False)
""",
["conversion(sessions)"],
given="""
import pandas as pd
sessions = pd.DataFrame({
    "channel":   ["ads", "seo", "ads", "email", "seo", "ads", "email", "seo", "ads", "email"],
    "converted": [0, 1, 1, 1, 0, 0, 1, 1, 0, 0],
})
"""),

S("Hard", "Tricky", "Cart Abandoners",
"""
Return the `user_id` of users who **added something to the cart but never purchased** (on any date).
""",
"""
SELECT DISTINCT e.user_id
FROM web_events e
WHERE e.event_type = 'add_to_cart'
  AND NOT EXISTS (SELECT 1 FROM web_events p
                  WHERE p.user_id = e.user_id AND p.event_type = 'purchase')
ORDER BY e.user_id;
"""),

P("Hard", "Tricky", "The Paradox in the A/B Test",
"""
Design A and design B were tested on mobile and desktop users. Write `ab_rates(df)` that returns a dictionary:
`{'A': {'mobile': %, 'desktop': %, 'overall': %}, 'B': {...}}` (conversion %, 1 decimal).

Which design wins in each segment, and which wins overall? How can both be true, and which design would you ship?
""",
"""
def ab_rates(df):
    out = {}
    for design, g in df.groupby("design"):
        rates = (g.set_index("segment")["converted"] / g.set_index("segment")["users"] * 100).round(1).to_dict()
        rates["overall"] = round(float(g["converted"].sum() / g["users"].sum() * 100), 1)
        out[design] = rates
    return out
""",
["ab_rates(test)"],
given="""
import pandas as pd
test = pd.DataFrame({
    "design":    ["A", "A", "B", "B"],
    "segment":   ["mobile", "desktop", "mobile", "desktop"],
    "users":     [87, 263, 270, 80],
    "converted": [81, 192, 234, 55],
})
"""),
])

# ============================ DAY 26 ============================
day(26, "Visual-ready Data & Growth Metrics",
    "Preparing data for charts (matplotlib), histograms, indexing to 100", "Monthly revenue, month-over-month growth, signup cohorts", [
P("Easy", "Direct", "Bar-chart Data",
"""
Write `bar_data(df)` that returns revenue (`price × units`) per category as a Series sorted **highest first** —
ready for `bar_data(df).plot(kind='bar')`. (Plot it yourself in your notebook.)
""",
"""
def bar_data(df):
    return (df["price"] * df["units"]).groupby(df["category"]).sum().sort_values(ascending=False)
""",
["bar_data(sales)"],
given="""
import pandas as pd
sales = pd.DataFrame({
    "category": ["Electronics", "Home", "Electronics", "Stationery", "Home"],
    "price":    [799, 1299, 2499, 249, 349],
    "units":    [6, 4, 4, 15, 12],
})
"""),

S("Easy", "Direct", "Monthly Delivered Revenue",
"""
Return each month (`YYYY-MM`) with the revenue from **delivered** orders as `revenue`, in month order.
""",
"""
SELECT SUBSTR(o.order_date, 1, 7) AS month,
       SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY SUBSTR(o.order_date, 1, 7)
ORDER BY month;
"""),

P("Easy", "Data-based", "Histogram Buckets",
"""
Write `age_buckets(ages)` that returns how many ages fall into the bins 18–25, 25–35, 35–45 and 45–60, using
`np.histogram`. (Each bin includes its left edge; the last bin also includes 60.)
""",
"""
import numpy as np

def age_buckets(ages):
    counts, _ = np.histogram(ages, bins=[18, 25, 35, 45, 60])
    return counts.tolist()
""",
["age_buckets([19, 22, 25, 31, 34, 35, 41, 44, 52, 60, 23])"]),

S("Medium", "Situation-based", "Month-over-Month Growth",
"""
Leadership asks: *how fast is delivered revenue growing each month?* Return `month`, `revenue`, `prev_revenue` and
`mom_growth_pct` ((revenue − prev) ÷ prev × 100, rounded to 1 decimal).
""",
"""
WITH monthly AS (
    SELECT SUBSTR(o.order_date, 1, 7) AS month,
           SUM(oi.quantity * oi.unit_price) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'delivered'
    GROUP BY SUBSTR(o.order_date, 1, 7)
)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
                   / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;
"""),

P("Medium", "Indirect", "Cumulative Sign-ups Line",
"""
The board deck needs a line chart of **total customers to date** at the end of each month.
Write `cumulative_signups(dates)` that returns a Series indexed by month (`YYYY-MM`) with the running total.
""",
"""
import pandas as pd

def cumulative_signups(dates):
    months = pd.to_datetime(pd.Series(dates)).dt.strftime("%Y-%m")
    return months.value_counts().sort_index().cumsum()
""",
["cumulative_signups(['2025-01-05', '2025-01-12', '2025-02-03', '2025-02-14', '2025-03-01', '2025-03-09', '2025-03-20', '2025-05-05'])"]),

S("Hard", "Tricky", "Signup Cohorts",
"""
For each signup month, return `signup_month`, `customers` (how many signed up) and `ordered_within_30d`
(how many placed their **first** order within 30 days of signing up). Months where nobody converted must still appear.
""",
"""
WITH first_orders AS (
    SELECT customer_id, MIN(order_date) AS first_order
    FROM orders
    GROUP BY customer_id
)
SELECT SUBSTR(c.signup_date, 1, 7) AS signup_month,
       COUNT(*) AS customers,
       SUM(CASE WHEN JULIANDAY(f.first_order) - JULIANDAY(c.signup_date) <= 30 THEN 1 ELSE 0 END)
         AS ordered_within_30d
FROM customers c
LEFT JOIN first_orders f ON c.customer_id = f.customer_id
GROUP BY SUBSTR(c.signup_date, 1, 7)
ORDER BY signup_month;
""", note="Customers with no order give NULL in the CASE comparison, so they count as 0 — that's why LEFT JOIN + CASE works."),

P("Hard", "Tricky", "Index to 100",
"""
Two KPIs live on very different scales (revenue in lakhs, app ratings around 4). Plotting them on one axis hides the
rating trend. Write `index_100(df)` that rescales **every column** so its first value is 100, rounded to 1 decimal.
""",
"""
def index_100(df):
    return (df / df.iloc[0] * 100).round(1)
""",
["index_100(kpis)"],
given="""
import pandas as pd
kpis = pd.DataFrame({"revenue": [250000, 275000, 260000, 310000], "rating": [4.0, 4.1, 4.3, 4.2]},
                    index=["Jan", "Feb", "Mar", "Apr"])
"""),
])

# ============================ DAY 27 ============================
day(27, "EDA & Advanced Window Patterns",
    "Exploratory data analysis: missing values, cardinality, segment comparison", "Top-N per group, gaps and islands", [
P("Easy", "Direct", "Missing Values Report",
"""
Write `missing_report(df)` that returns the number of missing values in each column.
""",
"""
def missing_report(df):
    return df.isnull().sum()
""",
["missing_report(survey)"],
given="""
import pandas as pd
import numpy as np
survey = pd.DataFrame({
    "age":    [25, np.nan, 31, 40, np.nan],
    "city":   ["Delhi", "Pune", None, "Delhi", "Goa"],
    "income": [50000, 62000, 58000, np.nan, 45000],
})
"""),

S("Easy", "Direct", "Best-selling Product by Units",
"""
Return the `product_name` and total `units_sold` of the product with the most units sold (all orders).
""",
"""
SELECT p.product_name, SUM(oi.quantity) AS units_sold
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC
LIMIT 1;
"""),

P("Easy", "Data-based", "Column Cardinality",
"""
Write `cardinality(df)` that returns the number of unique values in each column.
""",
"""
def cardinality(df):
    return df.nunique()
""",
["cardinality(orders)"],
given="""
import pandas as pd
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "city":     ["Delhi", "Pune", "Delhi", "Goa", "Pune"],
    "channel":  ["app", "app", "web", "app", "app"],
})
"""),

S("Medium", "Situation-based", "Top 2 Products per Category",
"""
Category managers want their **top 2 products by revenue** (all orders). Return `category`, `product_name`, `revenue`
and `rnk`, ordered by category and rank.
""",
"""
WITH rev AS (
    SELECT p.category, p.product_name, SUM(oi.quantity * oi.unit_price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category, p.product_name
),
ranked AS (
    SELECT category, product_name, revenue,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
    FROM rev
)
SELECT category, product_name, revenue, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY category, rnk;
"""),

P("Medium", "Indirect", "Where Do Baskets Run Biggest?",
"""
Write `top_city(df)` that returns `(city, average_order_value)` for the city with the highest average order value,
rounded to 2 decimals.
""",
"""
def top_city(df):
    aov = df.groupby("city")["amount"].mean()
    return aov.idxmax(), round(float(aov.max()), 2)
""",
["top_city(orders)"],
given="""
import pandas as pd
orders = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Goa", "Pune", "Goa", "Delhi"],
    "amount": [1200, 800, 950, 2100, 640, 300, 1500],
})
"""),

S("Hard", "Tricky", "Login Streaks (Gaps & Islands)",
"""
Return every login **streak of 2 or more consecutive days**: `user_id`, `streak_start`, `streak_end` and `days`.
Remove duplicate logins first. Order by `user_id`, `streak_start`.
""",
"""
WITH days AS (
    SELECT DISTINCT user_id, login_date FROM user_logins
),
grp AS (
    SELECT user_id, login_date,
           JULIANDAY(login_date)
             - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) AS island
    FROM days
)
SELECT user_id,
       MIN(login_date) AS streak_start,
       MAX(login_date) AS streak_end,
       COUNT(*)        AS days
FROM grp
GROUP BY user_id, island
HAVING COUNT(*) >= 2
ORDER BY user_id, streak_start;
""", note="Consecutive dates minus a running row number give the same value — that constant identifies each 'island'."),

P("Hard", "Tricky", "Average of Averages",
"""
A summary table has, per city, the number of orders and the average order value. A teammate reports the company
average order value as the simple mean of the city averages. Write `aov_check(df)` that returns
`(simple_mean, true_weighted_mean)`, both rounded to 2 decimals. Which one is correct, and why?
""",
"""
def aov_check(df):
    simple = df["avg_order_value"].mean()
    weighted = (df["avg_order_value"] * df["orders"]).sum() / df["orders"].sum()
    return round(float(simple), 2), round(float(weighted), 2)
""",
["aov_check(summary)"],
given="""
import pandas as pd
summary = pd.DataFrame({
    "city": ["Delhi", "Pune", "Goa"],
    "orders": [900, 80, 20],
    "avg_order_value": [1000.0, 2500.0, 4000.0],
})
"""),
])

# ============================ DAY 28 ============================
day(28, "Feature Engineering & Pivoting in SQL",
    "One-hot / ordinal encoding, binning, train–test leakage", "Conditional aggregation, building feature tables, pivoting", [
P("Easy", "Direct", "One-hot Encode",
"""
Write `one_hot(df)` that one-hot encodes the `channel` column with `pd.get_dummies`, producing 0/1 integers.
""",
"""
import pandas as pd

def one_hot(df):
    return pd.get_dummies(df, columns=["channel"], dtype=int)
""",
["one_hot(sessions)"],
given="""
import pandas as pd
sessions = pd.DataFrame({"session": [1, 2, 3, 4], "channel": ["app", "web", "app", "email"]})
"""),

S("Easy", "Direct", "Active vs Inactive per Category",
"""
Return each `category` with `active_products` and `inactive_products` in one row per category.
""",
"""
SELECT category,
       SUM(CASE WHEN is_active = 1 THEN 1 ELSE 0 END) AS active_products,
       SUM(CASE WHEN is_active = 0 THEN 1 ELSE 0 END) AS inactive_products
FROM products
GROUP BY category
ORDER BY category;
"""),

P("Easy", "Data-based", "Age Groups",
"""
Write `age_groups(ages)` that bins ages into `'18-24'`, `'25-34'`, `'35-44'`, `'45+'` with `pd.cut` and returns the labels as a list.
""",
"""
import pandas as pd

def age_groups(ages):
    groups = pd.cut(pd.Series(ages), bins=[17, 24, 34, 44, 120], labels=["18-24", "25-34", "35-44", "45+"])
    return groups.astype(str).tolist()
""",
["age_groups([18, 24, 25, 34, 35, 44, 45, 70])"]),

S("Medium", "Situation-based", "Customer Feature Table",
"""
The data science team needs one row per customer **who has ordered**, with features: `total_orders`,
`delivered_orders`, `has_cancelled` (1 if any order was cancelled, else 0) and `last_order_date`. Order by `customer_id`.
""",
"""
SELECT customer_id,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered_orders,
       MAX(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS has_cancelled,
       MAX(order_date) AS last_order_date
FROM orders
GROUP BY customer_id
ORDER BY customer_id;
"""),

P("Medium", "Indirect", "Encode T-shirt Sizes",
"""
Sizes have a natural order: S < M < L < XL. Write `encode_sizes(sizes)` that maps them to 1, 2, 3, 4 and any
unknown size to −1. Return a list of ints. Why is one-hot encoding a poorer choice here?
""",
"""
import pandas as pd

def encode_sizes(sizes):
    order = {"S": 1, "M": 2, "L": 3, "XL": 4}
    return pd.Series(sizes).map(order).fillna(-1).astype(int).tolist()
""",
["encode_sizes(['M', 'S', 'XL', 'XXL', 'L', None])"]),

S("Hard", "Tricky", "Category × Month Revenue Grid",
"""
Build a report with one row per `category` and one column per month — `jan_rev` … `jun_rev` — holding **delivered**
revenue (0 where none). Use conditional aggregation, not six queries.
""",
"""
SELECT p.category,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '01' THEN oi.quantity * oi.unit_price ELSE 0 END) AS jan_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '02' THEN oi.quantity * oi.unit_price ELSE 0 END) AS feb_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '03' THEN oi.quantity * oi.unit_price ELSE 0 END) AS mar_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '04' THEN oi.quantity * oi.unit_price ELSE 0 END) AS apr_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '05' THEN oi.quantity * oi.unit_price ELSE 0 END) AS may_rev,
       SUM(CASE WHEN SUBSTR(o.order_date, 6, 2) = '06' THEN oi.quantity * oi.unit_price ELSE 0 END) AS jun_rev
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.category
ORDER BY p.category;
""", ref="Similar to LeetCode 1179 – Reformat Department Table"),

P("Hard", "Tricky", "Scale Without Leaking",
"""
A model is trained on `train` and evaluated on `test`. A teammate standardises each set with **its own** mean and std.
Write `scale_test(train, test)` that standardises the test values correctly — using the **train** mean and
population std — and returns them rounded to 2 decimals. Why is the teammate's approach a form of data leakage?
""",
"""
import numpy as np

def scale_test(train, test):
    mu, sigma = np.mean(train), np.std(train)
    return np.round((np.array(test) - mu) / sigma, 2).tolist()
""",
["scale_test([10, 12, 14, 16, 18], [11, 20, 9])"]),
])

# ============================ DAY 29 ============================
day(29, "Mock Interview Day",
    "Classic interview problems (arrays, hashing, strings)", "Classic interview SQL (Nth highest, top-N, rates)", [
P("Easy", "Direct", "Missing Invoice Number",
"""
Invoice numbers `0..n` were issued, but one is missing from the list of `n` numbers. Write `missing_number(nums)`
that finds it in O(n) time and O(1) extra space.
""",
"""
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
""",
["missing_number([3, 0, 1])", "missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1])"], ref="LeetCode 268 – Missing Number"),

S("Easy", "Direct", "Third Highest Salary",
"""
Return the **third highest distinct salary** as `third_highest_salary`. Use `DENSE_RANK()`.
""",
"""
SELECT DISTINCT salary AS third_highest_salary
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
      FROM employees
      WHERE salary IS NOT NULL) t
WHERE rnk = 3;
""", ref="LeetCode 177 – Nth Highest Salary"),

P("Easy", "Data-based", "First Unique Character",
"""
Write `first_unique(s)` that returns the index of the first character that appears exactly once, or −1.
""",
"""
from collections import Counter

def first_unique(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1
""",
["first_unique('leetcode')", "first_unique('loveleetcode')", "first_unique('aabb')"],
ref="LeetCode 387 – First Unique Character in a String"),

S("Medium", "Situation-based", "Top 3 Salaries per Department",
"""
Return `department`, `employee` and `salary` for employees whose salary is among the **top three distinct salaries**
of their department. Order by department, then salary descending, then employee.
""",
"""
WITH ranked AS (
    SELECT d.department_name AS department, e.name AS employee, e.salary,
           DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN departments d ON e.department_id = d.department_id
    WHERE e.salary IS NOT NULL
)
SELECT department, employee, salary
FROM ranked
WHERE rnk <= 3
ORDER BY department, salary DESC, employee;
""", ref="LeetCode 185 – Department Top Three Salaries"),

P("Medium", "Data-based", "Top k Frequent Products",
"""
Write `top_k(items, k)` that returns the `k` most frequent items, most frequent first (ties broken alphabetically).
""",
"""
from collections import Counter

def top_k(items, k):
    counts = Counter(items)
    return [item for item, _ in sorted(counts.items(), key=lambda t: (-t[1], t[0]))[:k]]
""",
["top_k(['mug', 'pen', 'mug', 'lamp', 'pen', 'mug', 'hub', 'hub'], 2)"], ref="LeetCode 347 – Top K Frequent Elements"),

S("Hard", "Situation-based", "First Orders Delivered",
"""
Of all customers who have ordered, what percentage had their **first order delivered**?
Return it as `first_order_delivered_pct`, rounded to 2 decimals.
""",
"""
WITH firsts AS (
    SELECT customer_id, status,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS rn
    FROM orders
)
SELECT ROUND(100.0 * SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) / COUNT(*), 2)
       AS first_order_delivered_pct
FROM firsts
WHERE rn = 1;
""", ref="Similar to LeetCode 1174 – Immediate Food Delivery II"),

P("Hard", "Tricky", "Product of Everything Else",
"""
Write `except_self(nums)` that returns a list where each element is the product of all **other** elements.
Do it in O(n) **without division** (the list may contain zeros).
""",
"""
def except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
""",
["except_self([1, 2, 3, 4])", "except_self([-1, 1, 0, -3, 3])"], ref="LeetCode 238 – Product of Array Except Self"),
])

# ============================ DAY 30 ============================
CAPSTONE_DATA = """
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
"""

day(30, "Capstone: End-to-End Analysis",
    "pandas analysis pipeline and insight writing", "Business KPIs: RFM, repeat purchase rate", [
S("Easy", "Direct", "Headline KPIs",
"""
Return, in one row, the number of delivered orders as `delivered_orders` and their total revenue as `delivered_revenue`.
""",
"""
SELECT COUNT(DISTINCT o.order_id) AS delivered_orders,
       SUM(oi.quantity * oi.unit_price) AS delivered_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered';
""", note="COUNT(DISTINCT order_id) — after joining order_items, an order with 2 lines appears twice."),

P("Easy", "Data-based", "Load and Total",
"""
Load the starter `records` into a DataFrame and write `total_revenue(records)` that returns total revenue (`qty × price`).
""",
"""
def total_revenue(records):
    df = pd.DataFrame(records)
    return int((df["qty"] * df["price"]).sum())
""",
["total_revenue(records)"], given=CAPSTONE_DATA),

P("Easy", "Data-based", "Revenue by Month",
"""
Using the same `records`, write `monthly_revenue(records)` that returns revenue per month (`YYYY-MM`) as a Series.
""",
"""
def monthly_revenue(records):
    df = pd.DataFrame(records)
    df["month"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m")
    return (df["qty"] * df["price"]).groupby(df["month"]).sum()
""",
["monthly_revenue(records)"], given=CAPSTONE_DATA),

S("Medium", "Situation-based", "RFM Table",
"""
Build an RFM table for customers with delivered orders, as of **2025-06-30**:
- `recency_days` — days since their last delivered order
- `frequency` — number of delivered orders
- `monetary` — delivered revenue

Order by `monetary` descending.
""",
"""
WITH delivered AS (
    SELECT o.customer_id, o.order_id, o.order_date,
           SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'delivered'
    GROUP BY o.customer_id, o.order_id, o.order_date
)
SELECT customer_id,
       CAST(JULIANDAY('2025-06-30') - JULIANDAY(MAX(order_date)) AS INT) AS recency_days,
       COUNT(*) AS frequency,
       SUM(order_total) AS monetary
FROM delivered
GROUP BY customer_id
ORDER BY monetary DESC;
"""),

P("Medium", "Situation-based", "Segment the Customers",
"""
Given an RFM DataFrame, write `segment(rfm)` that adds a `segment` column:
- `Champion` — recency ≤ 30 days **and** frequency ≥ 2
- `At risk` — recency > 90 days
- `Regular` — everyone else

Return the DataFrame.
""",
"""
import numpy as np

def segment(rfm):
    out = rfm.copy()
    out["segment"] = np.select(
        [(out["recency_days"] <= 30) & (out["frequency"] >= 2), out["recency_days"] > 90],
        ["Champion", "At risk"], default="Regular")
    return out
""",
["segment(rfm)"],
given="""
import pandas as pd
rfm = pd.DataFrame({
    "customer_id":  [1, 2, 10, 5, 9],
    "recency_days": [33, 71, 20, 114, 27],
    "frequency":    [4, 2, 2, 1, 1],
    "monetary":     [7988, 5697, 3592, 1294, 1799],
})
"""),

S("Hard", "Tricky", "Repeat Purchase Rate",
"""
Among customers with **at least one delivered order**, what percentage have **two or more** delivered orders?
Return `customers`, `repeat_customers` and `repeat_rate_pct` (1 decimal).
""",
"""
WITH per_customer AS (
    SELECT customer_id, COUNT(*) AS delivered_orders
    FROM orders
    WHERE status = 'delivered'
    GROUP BY customer_id
)
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN delivered_orders >= 2 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN delivered_orders >= 2 THEN 1 ELSE 0 END) / COUNT(*), 1) AS repeat_rate_pct
FROM per_customer;
"""),

P("Hard", "Situation-based", "Write the Insight",
"""
Analysis is only useful when it is communicated. Write `insight(monthly)` where `monthly` is `{month: revenue}` (in order).
Return a one-line string in exactly this format:

`Best growth: <month> (+<pct>% vs <previous month>). Total: ₹<total with commas>.`

where `<pct>` is the largest month-over-month growth rounded to 1 decimal.
""",
"""
def insight(monthly):
    months = list(monthly)
    best_month, best_pct = None, None
    for prev, cur in zip(months, months[1:]):
        pct = (monthly[cur] - monthly[prev]) / monthly[prev] * 100
        if best_pct is None or pct > best_pct:
            best_month, best_prev, best_pct = cur, prev, pct
    total = sum(monthly.values())
    return f"Best growth: {best_month} (+{best_pct:.1f}% vs {best_prev}). Total: ₹{total:,}."
""",
["insight({'2025-04': 2897, '2025-05': 4036, '2025-06': 4497})",
 "insight({'Jan': 100000, 'Feb': 90000, 'Mar': 135000, 'Apr': 150000})"]),
])
