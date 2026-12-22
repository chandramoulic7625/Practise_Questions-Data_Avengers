from qbank import day, P, S

# ============================ DAY 08 ============================
day(8, "Functions & INNER JOIN",
    "Functions, default arguments, *args", "INNER JOIN (2 and 3 tables)", [
P("Easy", "Direct", "Final Price with Defaults",
"""
Write `final_price(price, discount=0, tax=0.18)` that applies the discount percentage first and then the tax rate.
Return the result rounded to 2 decimals.
""",
"""
def final_price(price, discount=0, tax=0.18):
    after_discount = price * (1 - discount / 100)
    return round(after_discount * (1 + tax), 2)
""",
["final_price(1000)", "final_price(1000, 10)", "final_price(1000, discount=10, tax=0.05)"]),

S("Easy", "Direct", "June Orders with Names",
"""
Return `order_id`, the customer's `name` and `order_date` for every order placed in **June 2025**, ordered by `order_id`.
""",
"""
SELECT o.order_id, c.name, o.order_date
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_date BETWEEN '2025-06-01' AND '2025-06-30'
ORDER BY o.order_id;
"""),

S("Easy", "Data-based", "Employees with Department",
"""
Return each employee's `name` with their `department_name`, ordered by `emp_id`.
Only employees who belong to a department should appear.
""",
"""
SELECT e.name, d.department_name
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
ORDER BY e.emp_id;
""", note="Ayesha (no department) disappears — that is what INNER JOIN does."),

P("Medium", "Indirect", "Average Rating, Any Number of Inputs",
"""
Ratings arrive one by one, and the number of ratings is not fixed. Write `average_rating(*ratings)` that returns the
average rounded to 1 decimal, or `0` when no rating was passed.
""",
"""
def average_rating(*ratings):
    if not ratings:
        return 0
    return round(sum(ratings) / len(ratings), 1)
""",
["average_rating(4, 5, 3)", "average_rating(5)", "average_rating()"]),

S("Medium", "Situation-based", "Revenue by Category",
"""
The category managers want to know how much each category has sold across **all** order lines.
Return `category` and `revenue` (`quantity × unit_price`), highest revenue first.
""",
"""
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
"""),

P("Hard", "Tricky", "The Shared Shopping Cart Bug",
"""
A teammate wrote this function. Calling it twice for two **different** customers returns `['pen', 'book']` the second time.

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart
```

Explain the bug and write a fixed `add_item(item, cart=None)` so that each call without a cart starts a new cart.
""",
"""
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
""",
["add_item('pen')", "add_item('book')", "add_item('mug', ['lamp'])"]),

S("Hard", "Tricky", "Top Spender",
"""
Find the customer who spent the most on **delivered** orders.
Return `name` and `total_spent` (sum of `quantity × unit_price`).
""",
"""
SELECT c.name, SUM(oi.quantity * oi.unit_price) AS total_spent
FROM orders o
JOIN customers c   ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY c.customer_id, c.name
ORDER BY total_spent DESC
LIMIT 1;
"""),
])

# ============================ DAY 09 ============================
day(9, "Comprehensions & LEFT JOIN",
    "List/dict comprehensions, lambda, sorted with key", "LEFT JOIN, anti-join (IS NULL)", [
P("Easy", "Direct", "Squares of Even Numbers",
"""
Using a **list comprehension**, write `even_squares(nums)` that returns the squares of the even numbers only.
""",
"""
def even_squares(nums):
    return [n * n for n in nums if n % 2 == 0]
""",
["even_squares([1, 2, 3, 4, 5, 6])", "even_squares([7, 9])"]),

S("Easy", "Direct", "Customers Who Never Ordered",
"""
Return the `name` of every customer who has **never placed an order**.
""",
"""
SELECT c.name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
""", ref="LeetCode 183 – Customers Who Never Order"),

P("Easy", "Data-based", "Sort Staff by Salary",
"""
Given a list of `(name, salary)` tuples, write `by_salary(staff)` that returns the names sorted by salary, highest first.
Use `sorted` with a `lambda` key.
""",
"""
def by_salary(staff):
    return [name for name, _ in sorted(staff, key=lambda t: t[1], reverse=True)]
""",
["by_salary([('Asha', 52000), ('Ben', 75000), ('Chirag', 61000)])"]),

S("Medium", "Indirect", "Dead Stock",
"""
The warehouse wants to clear products that have **never appeared in any order**.
Return their `product_id` and `product_name`.
""",
"""
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE oi.order_id IS NULL;
"""),

P("Medium", "Situation-based", "High-value Successful Transactions",
"""
Payments arrive as dictionaries. Write `flagged_ids(txns)` that returns the `id`s of transactions with
`amount > 1000` **and** `status == 'success'`, using a single comprehension.
""",
"""
def flagged_ids(txns):
    return [t["id"] for t in txns if t["amount"] > 1000 and t["status"] == "success"]
""",
["flagged_ids([{'id': 1, 'amount': 1500, 'status': 'success'}, {'id': 2, 'amount': 900, 'status': 'success'}, "
 "{'id': 3, 'amount': 2500, 'status': 'failed'}, {'id': 4, 'amount': 1001, 'status': 'success'}])"]),

S("Hard", "Tricky", "Order Count for Every Customer",
"""
Return **every** customer's `name` with their number of orders as `order_count` — customers with no orders must show `0`.
Order by `customer_id`.
""",
"""
SELECT c.name, COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
""", note="COUNT(*) would give 1 (not 0) for customers without orders, because the LEFT JOIN still produces one row for them."),

P("Hard", "Tricky", "Transpose a Data Table",
"""
A table is stored as a list of rows. Write `transpose(rows)` that returns the list of columns.
Solve it in one line (hint: `zip` and unpacking).
""",
"""
def transpose(rows):
    return [list(col) for col in zip(*rows)]
""",
["transpose([[1, 2, 3], [4, 5, 6]])", "transpose([['id', 'name'], [1, 'Asha'], [2, 'Ben']])"]),
])

# ============================ DAY 10 ============================
day(10, "Error Handling & SELF JOIN",
    "try / except, catching specific errors, raising errors", "SELF JOIN", [
P("Easy", "Direct", "Safe Divide",
"""
Write `safe_divide(a, b)` that returns `a / b` rounded to 2 decimals, or `None` when `b` is zero.
Use `try/except` instead of an `if`.
""",
"""
def safe_divide(a, b):
    try:
        return round(a / b, 2)
    except ZeroDivisionError:
        return None
""",
["safe_divide(10, 4)", "safe_divide(5, 0)"]),

S("Easy", "Direct", "Who Reports to Whom",
"""
Return each employee's `name` as `employee` and their manager's name as `manager`, for employees who have a manager.
Order by the employee's `emp_id`.
""",
"""
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
ORDER BY e.emp_id;
"""),

P("Easy", "Data-based", "Clean Integer List",
"""
A CSV column was read as text. Write `to_ints(values)` that converts each value to an `int`, skipping values that
cannot be converted (like `'x'` or `'3.5'`).
""",
"""
def to_ints(values):
    out = []
    for v in values:
        try:
            out.append(int(v))
        except ValueError:
            pass
    return out
""",
["to_ints(['10', 'x', '3.5', '7', ' 8 '])"]),

S("Medium", "Situation-based", "Earning More Than the Boss",
"""
HR suspects some employees earn more than their own manager. Return the `name` of those employees.
""",
"""
SELECT e.name
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
""", ref="LeetCode 181 – Employees Earning More Than Their Managers"),

P("Medium", "Indirect", "Config Parser",
"""
A config file has lines like `key=value`. Write `parse_config(lines)` that returns a tuple `(config, bad_lines)`:
- `config` — dict of valid key/value pairs (strip spaces)
- `bad_lines` — list of **1-based line numbers** that are not in `key=value` form (blank lines are ignored, not bad)
""",
"""
def parse_config(lines):
    config, bad = {}, []
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            key, value = line.split("=")
            if not key.strip():
                raise ValueError
            config[key.strip()] = value.strip()
        except ValueError:
            bad.append(i)
    return config, bad
""",
["parse_config(['host = db.local', 'port=5432', '', 'debug', 'a=b=c', '=oops'])"]),

S("Hard", "Tricky", "Managers with 2+ Direct Reports",
"""
Return the `name` of every manager who has **at least 2 direct reports**, ordered by name.
""",
"""
SELECT m.name
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
GROUP BY m.emp_id, m.name
HAVING COUNT(*) >= 2
ORDER BY m.name;
""", ref="LeetCode 570 – Managers with at Least 5 Direct Reports"),

P("Hard", "Tricky", "Order Validator",
"""
Write `validate_order(order)` that **raises** errors for a bad order dictionary:
- `KeyError("missing qty")` if `qty` is missing
- `ValueError("qty must be positive")` if `qty <= 0`
- `TypeError("price must be a number")` if `price` is not an `int` or `float`

Then write `check(order)` that calls it and returns `'OK'` or `'<ErrorName>: <message>'`.
""",
"""
def validate_order(order):
    if "qty" not in order:
        raise KeyError("missing qty")
    if order["qty"] <= 0:
        raise ValueError("qty must be positive")
    if not isinstance(order.get("price"), (int, float)):
        raise TypeError("price must be a number")

def check(order):
    try:
        validate_order(order)
        return "OK"
    except (KeyError, ValueError, TypeError) as e:
        msg = e.args[0]
        return f"{type(e).__name__}: {msg}"
""",
["check({'qty': 2, 'price': 99.5})", "check({'price': 10})", "check({'qty': 0, 'price': 10})", "check({'qty': 1, 'price': '10'})"]),
])

# ============================ DAY 11 ============================
day(11, "Files & Multi-table Joins",
    "Reading CSV and JSON files", "Joining 3+ tables, joins with filters", [
P("Easy", "Direct", "Count Data Rows",
"""
Write `count_rows(path)` that returns the number of **data rows** in a CSV file (do not count the header).
Use the `csv` module.
""",
"""
import csv

def count_rows(path):
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader)
        return sum(1 for _ in reader)
""",
["count_rows('sales.csv')"],
given="""
# creates the sample file used by the examples
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\\n1,North,1200\\n2,South,800\\n3,North,450\\n4,East,1500\\n')
"""),

S("Easy", "Direct", "Inside Order 1005",
"""
Return `product_name` and `quantity` for every product in order **1005**.
""",
"""
SELECT p.product_name, oi.quantity
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
WHERE oi.order_id = 1005;
"""),

P("Easy", "Data-based", "Active Users from JSON",
"""
An API returns a JSON string. Write `active_names(json_text)` that returns the names of users whose `active` flag is true.
""",
"""
import json

def active_names(json_text):
    users = json.loads(json_text)
    return [u["name"] for u in users if u["active"]]
""",
["""active_names('[{"name": "Asha", "active": true}, {"name": "Ben", "active": false}, {"name": "Chirag", "active": true}]')"""]),

S("Medium", "Situation-based", "Biggest Delivered Orders",
"""
For the monthly review, show the **5 biggest delivered orders**: `order_id`, customer `name` and `order_total`
(sum of `quantity × unit_price`), biggest first.
""",
"""
SELECT o.order_id, c.name, SUM(oi.quantity * oi.unit_price) AS order_total
FROM orders o
JOIN customers c    ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY o.order_id, c.name
ORDER BY order_total DESC
LIMIT 5;
"""),

P("Medium", "Situation-based", "Revenue per Region from CSV",
"""
Write `revenue_by_region(path)` that reads the CSV with `csv.DictReader` and returns a dictionary
`{region: total_amount}` sorted by region name.
""",
"""
import csv

def revenue_by_region(path):
    totals = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            totals[row["region"]] = totals.get(row["region"], 0) + int(row["amount"])
    return dict(sorted(totals.items()))
""",
["revenue_by_region('sales.csv')"],
given="""
with open('sales.csv', 'w') as f:
    f.write('order_id,region,amount\\n1,North,1200\\n2,South,800\\n3,North,450\\n4,East,1500\\n5,South,300\\n')
"""),

P("Hard", "Tricky", "Robust CSV Total",
"""
A messy export has blank lines, missing amounts and text in the amount column.
Write `robust_total(path)` that returns `(total, skipped)` — the sum of all valid amounts (they may have decimals)
and the number of **non-blank** rows that were skipped.
""",
"""
import csv

def robust_total(path):
    total, skipped = 0.0, 0
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if not any((v or "").strip() for v in row.values()):
                continue
            try:
                total += float(row["amount"])
            except (TypeError, ValueError):
                skipped += 1
    return round(total, 2), skipped
""",
["robust_total('messy.csv')"],
given="""
with open('messy.csv', 'w') as f:
    f.write('order_id,amount\\n1,1200\\n\\n2,abc\\n3,\\n4,99.5\\n5,300\\n')
"""),

S("Hard", "Tricky", "Headcount for Every Department",
"""
Return **every** `department_name` with its number of employees as `headcount` — departments with nobody must show `0`.
Order by `headcount` descending, then department name.
""",
"""
SELECT d.department_name, COUNT(e.emp_id) AS headcount
FROM departments d
LEFT JOIN employees e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY headcount DESC, d.department_name;
"""),
])

# ============================ DAY 12 ============================
day(12, "OOP & CASE WHEN",
    "Classes, objects, methods, attributes", "CASE WHEN, conditional logic in SQL", [
P("Easy", "Direct", "Product Class",
"""
Create a class `Product` with attributes `name` and `price`, and a method `price_with_tax(rate=0.18)` that returns
the price including tax, rounded to 2 decimals.
""",
"""
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_tax(self, rate=0.18):
        return round(self.price * (1 + rate), 2)
""",
["Product('Mouse', 799).price_with_tax()", "Product('Pen', 100).price_with_tax(0.05)"]),

S("Easy", "Direct", "Premium or Budget",
"""
Return `product_name`, `price` and a `segment` column that says `Premium` when the price is 1500 or more,
otherwise `Budget`. Order by price descending.
""",
"""
SELECT product_name, price,
       CASE WHEN price >= 1500 THEN 'Premium' ELSE 'Budget' END AS segment
FROM products
ORDER BY price DESC;
"""),

S("Easy", "Data-based", "Order Outcomes",
"""
Group orders into outcomes: `delivered` → `Success`; `cancelled` or `returned` → `Failed`; anything else → `In progress`.
Return `outcome` and `orders` (count), ordered by `orders` descending.
""",
"""
SELECT CASE
         WHEN status = 'delivered' THEN 'Success'
         WHEN status IN ('cancelled', 'returned') THEN 'Failed'
         ELSE 'In progress'
       END AS outcome,
       COUNT(*) AS orders
FROM orders
GROUP BY outcome
ORDER BY orders DESC;
"""),

P("Medium", "Situation-based", "Wallet Account",
"""
Create a class `Wallet` with:
- `deposit(amount)` — adds money
- `withdraw(amount)` — raises `ValueError("insufficient balance")` if the amount is more than the balance
- a `balance` attribute

Write `simulate(steps)` that applies a list of `('deposit'|'withdraw', amount)` steps and returns
`(final_balance, errors)` where `errors` counts the failed withdrawals.
""",
"""
class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient balance")
        self.balance -= amount

def simulate(steps):
    w, errors = Wallet(), 0
    for action, amount in steps:
        try:
            getattr(w, action)(amount)
        except ValueError:
            errors += 1
    return w.balance, errors
""",
["simulate([('deposit', 500), ('withdraw', 200), ('withdraw', 400), ('deposit', 100)])"]),

S("Medium", "Indirect", "Salary Bands",
"""
HR uses three bands: `Low` (below 80,000), `Average` (80,000 to 120,000 inclusive) and `High` (above 120,000).
Employees without a salary go into `Unknown`.
Return `band` and `employees` (count) for every band that has employees, ordered by band name.
""",
"""
SELECT CASE
         WHEN salary IS NULL THEN 'Unknown'
         WHEN salary < 80000 THEN 'Low'
         WHEN salary <= 120000 THEN 'Average'
         ELSE 'High'
       END AS band,
       COUNT(*) AS employees
FROM employees
GROUP BY band
ORDER BY band;
""", ref="Similar to LeetCode 1907 – Count Salary Categories",
note="Put the NULL check first — otherwise NULL salaries fall through to the ELSE branch and are counted as High."),

P("Hard", "Tricky", "The Shared Team List",
"""
This class has a bug: adding a member to one team also adds it to every other team.

```python
class Team:
    members = []
    def __init__(self, name):
        self.name = name
    def add(self, person):
        self.members.append(person)
```

Fix it so each team has its own list, and add a **class attribute** `count` that tracks how many teams were created.
Write `demo()` that creates teams A and B, adds `'Asha'` to A and `'Ben'` to B, and returns
`(A.members, B.members, Team.count)`.
""",
"""
class Team:
    count = 0

    def __init__(self, name):
        self.name = name
        self.members = []
        Team.count += 1

    def add(self, person):
        self.members.append(person)

def demo():
    Team.count = 0
    a, b = Team("A"), Team("B")
    a.add("Asha")
    b.add("Ben")
    return a.members, b.members, Team.count
""",
["demo()"]),

S("Hard", "Tricky", "Channel Split by Month",
"""
Return one row per month (`YYYY-MM`) with two columns: `app_orders` and `web_orders`, in month order.
Do it **without** writing two separate queries.
""",
"""
SELECT SUBSTR(order_date, 1, 7) AS month,
       SUM(CASE WHEN channel = 'app' THEN 1 ELSE 0 END) AS app_orders,
       SUM(CASE WHEN channel = 'web' THEN 1 ELSE 0 END) AS web_orders
FROM orders
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY month;
"""),
])

# ============================ DAY 13 ============================
day(13, "Two Pointers & String Functions",
    "Two pointers, sliding window", "UPPER, LOWER, LENGTH, SUBSTR, INSTR, TRIM, concatenation", [
P("Easy", "Direct", "Is Subsequence",
"""
Write `is_subsequence(s, t)` that returns `True` if all characters of `s` appear in `t` in the same order
(not necessarily next to each other).
""",
"""
def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)
""",
["is_subsequence('sql', 'structured query language')", "is_subsequence('axc', 'ahbgdc')"], ref="LeetCode 392 – Is Subsequence"),

S("Easy", "Direct", "Name Formatting",
"""
Return each customer's name in upper case as `name_upper` and the number of characters in the name as `name_length`.
Order by `customer_id`.
""",
"""
SELECT UPPER(name) AS name_upper, LENGTH(name) AS name_length
FROM customers
ORDER BY customer_id;
"""),

S("Easy", "Data-based", "Email Domains",
"""
For customers who have an email, return `name` and the part after `@` as `domain`, ordered by `customer_id`.
""",
"""
SELECT name, SUBSTR(email, INSTR(email, '@') + 1) AS domain
FROM customers
WHERE email IS NOT NULL
ORDER BY customer_id;
""", note="PostgreSQL: use `SPLIT_PART(email, '@', 2)` or `POSITION('@' IN email)` instead of INSTR."),

P("Medium", "Data-based", "Best k-day Sales Window",
"""
Write `best_window(sales, k)` that returns the **highest average** of any `k` consecutive days, rounded to 2 decimals.
Use a sliding window (do not re-sum every window).
""",
"""
def best_window(sales, k):
    window = sum(sales[:k])
    best = window
    for i in range(k, len(sales)):
        window += sales[i] - sales[i - k]
        best = max(best, window)
    return round(best / k, 2)
""",
["best_window([1, 12, -5, -6, 50, 3], 4)", "best_window([12000, 15000, 11000, 18000, 17500, 21000, 9000], 3)"],
ref="LeetCode 643 – Maximum Average Subarray I"),

P("Medium", "Indirect", "Gift Pair within Budget",
"""
Product prices are **sorted ascending**. Find two different products whose prices add up exactly to `budget`.
Write `gift_pair(prices, budget)` that returns their **1-based** positions, using two pointers (no dictionary).
""",
"""
def gift_pair(prices, budget):
    i, j = 0, len(prices) - 1
    while i < j:
        s = prices[i] + prices[j]
        if s == budget:
            return [i + 1, j + 1]
        if s < budget:
            i += 1
        else:
            j -= 1
    return []
""",
["gift_pair([2, 7, 11, 15], 9)", "gift_pair([149, 249, 349, 799, 1299], 1048)"],
ref="LeetCode 167 – Two Sum II (Input Array Is Sorted)"),

P("Hard", "Tricky", "Longest Unique Streak of Characters",
"""
Write `longest_unique(s)` that returns the length of the longest substring with **no repeating characters**.
""",
"""
def longest_unique(s):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best
""",
["longest_unique('abcabcbb')", "longest_unique('bbbbb')", "longest_unique('pwwkew')", "longest_unique('')"],
ref="LeetCode 3 – Longest Substring Without Repeating Characters"),

S("Hard", "Tricky", "Fix the Names",
"""
Customer names must be shown in proper case: first letter of **each word** upper case, the rest lower case
(every name has exactly two words). City names must have no extra spaces.
Return `customer_id`, `fixed_name` and `fixed_city`, for the customers whose name or city actually needed fixing.
""",
"""
SELECT customer_id,
       UPPER(SUBSTR(name, 1, 1)) || LOWER(SUBSTR(name, 2, INSTR(name, ' ') - 1))
       || UPPER(SUBSTR(name, INSTR(name, ' ') + 1, 1))
       || LOWER(SUBSTR(name, INSTR(name, ' ') + 2)) AS fixed_name,
       TRIM(city) AS fixed_city
FROM customers
WHERE name <> UPPER(SUBSTR(name, 1, 1)) || LOWER(SUBSTR(name, 2, INSTR(name, ' ') - 1))
              || UPPER(SUBSTR(name, INSTR(name, ' ') + 1, 1))
              || LOWER(SUBSTR(name, INSTR(name, ' ') + 2))
   OR city <> TRIM(city);
""", ref="Similar to LeetCode 1667 – Fix Names in a Table",
note="`||` joins strings in SQLite/PostgreSQL; in MySQL use CONCAT(). Comparisons are case-sensitive here."),
])

# ============================ DAY 14 ============================
day(14, "Week 2 Revision",
    "Mixed: functions, comprehensions, errors, algorithms", "Mixed: joins, CASE, string functions", [
P("Easy", "Direct", "All Positive?",
"""
Write `all_positive(values)` that returns `True` only if every value is greater than 0. Use the built-in `all()`.
""",
"""
def all_positive(values):
    return all(v > 0 for v in values)
""",
["all_positive([3, 8, 1])", "all_positive([3, 0, 1])", "all_positive([])"]),

S("Easy", "Direct", "Recent Hires",
"""
Return `name`, `department_name` and `hire_date` of employees hired **on or after 2022-01-01**, ordered by `hire_date`.
""",
"""
SELECT e.name, d.department_name, e.hire_date
FROM employees e
JOIN departments d ON e.department_id = d.department_id
WHERE e.hire_date >= '2022-01-01'
ORDER BY e.hire_date;
"""),

P("Easy", "Data-based", "Price Lookup",
"""
Write `price_lookup(products, prices)` that pairs two equal-length lists into a `{product: price}` dictionary.
""",
"""
def price_lookup(products, prices):
    return dict(zip(products, prices))
""",
["price_lookup(['mouse', 'hub', 'lamp'], [799, 1599, 1299])"]),

S("Medium", "Situation-based", "Average Order Value by Channel",
"""
Is the app or the website bringing bigger baskets? For **delivered** orders only, return `channel`, `orders`
and `avg_order_value` (average order total, rounded to 2 decimals).
""",
"""
SELECT o.channel,
       COUNT(*) AS orders,
       ROUND(AVG(t.order_total), 2) AS avg_order_value
FROM orders o
JOIN (SELECT order_id, SUM(quantity * unit_price) AS order_total
      FROM order_items GROUP BY order_id) t ON o.order_id = t.order_id
WHERE o.status = 'delivered'
GROUP BY o.channel
ORDER BY o.channel;
""", note="Total each order first; averaging line items directly would give the average line value, not the average order value."),

P("Medium", "Data-based", "Majority Vote",
"""
In a poll, one option received **more than half** of all votes. Write `majority(votes)` that returns it.
Bonus: solve it in O(1) extra space.
""",
"""
def majority(votes):
    candidate, count = None, 0
    for v in votes:
        if count == 0:
            candidate = v
        count += 1 if v == candidate else -1
    return candidate
""",
["majority(['app', 'web', 'app', 'app', 'store'])", "majority([2, 2, 1, 1, 1, 2, 2])"], ref="LeetCode 169 – Majority Element"),

P("Hard", "Tricky", "Merge Meeting Slots",
"""
Meeting slots are `[start, end]` pairs (not sorted). Write `merge_slots(slots)` that merges overlapping slots
(touching slots like `[1,4]` and `[4,5]` also merge) and returns them sorted.
""",
"""
def merge_slots(slots):
    merged = []
    for start, end in sorted(slots):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
""",
["merge_slots([[8, 10], [1, 3], [2, 6], [15, 18]])", "merge_slots([[1, 4], [4, 5]])"], ref="LeetCode 56 – Merge Intervals"),

S("Hard", "Tricky", "Multi-category Buyers",
"""
Return the `name` of customers who have bought products from **at least 2 different categories**
(any order status), with the number of categories as `categories`. Order by `categories` descending, then name.
""",
"""
SELECT c.name, COUNT(DISTINCT p.category) AS categories
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p     ON oi.product_id = p.product_id
GROUP BY c.customer_id, c.name
HAVING COUNT(DISTINCT p.category) >= 2
ORDER BY categories DESC, c.name;
"""),
])
