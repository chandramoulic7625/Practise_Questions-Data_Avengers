from qbank import day, P, S

# ============================ DAY 01 ============================
day(1, "Warm-up: Conditions & Basic SELECT",
    "Variables, operators, if-elif-else", "SELECT, WHERE, NULL comparisons", [
P("Easy", "Direct", "Discount Tier",
"""
Avenger Mart gives a discount based on the bill amount:

| Bill amount | Discount |
|---|---|
| 5000 or more | 20% |
| 2000 – 4999 | 10% |
| 500 – 1999 | 5% |
| below 500 | 0% |

Write a function `discount_percent(amount)` that returns the discount percentage as an integer.
""",
"""
def discount_percent(amount):
    if amount >= 5000:
        return 20
    elif amount >= 2000:
        return 10
    elif amount >= 500:
        return 5
    return 0
""",
given="""
# Bill amounts at the Avenger Mart counter today
bill_amounts = [6000, 2345, 2000, 1294, 499, 5000]
""",
test="""
for amount in bill_amounts:
    print(amount, "->", discount_percent(amount), "% discount")
"""),

S("Easy", "Direct", "Electronics Catalogue",
"""
Write a query to list the `product_name` and `price` of every product in the **Electronics** category, cheapest first.
""",
"""
SELECT product_name, price
FROM products
WHERE category = 'Electronics'
ORDER BY price;
""", ref="Similar to LeetCode 1757 – Recyclable and Low Fat Products"),

S("Easy", "Data-based", "Delhi Sign-ups",
"""
The Delhi city team wants to call every customer from **Delhi**.
Return the `name` and `signup_date` of these customers, ordered by `signup_date`.
""",
"""
SELECT name, signup_date
FROM customers
WHERE city = 'Delhi'
ORDER BY signup_date;
"""),

P("Medium", "Situation-based", "Delivery Fee Calculator",
"""
Delivery fee rules at Avenger Mart:

1. Members (`is_member=True`) never pay any delivery fee.
2. Otherwise the base fee is ₹40, but it is **waived** when `order_value >= 499`.
3. Non-members also pay a distance surcharge of ₹5 for **every km beyond 5 km** — even when the base fee is waived.

Write `delivery_fee(order_value, distance_km, is_member)` that returns the total fee.
""",
"""
def delivery_fee(order_value, distance_km, is_member):
    if is_member:
        return 0
    base = 0 if order_value >= 499 else 40
    surcharge = 5 * (distance_km - 5) if distance_km > 5 else 0
    return base + surcharge
""",
given="""
# Today's deliveries: (order_value, distance_km, is_member)
deliveries = [
    (300, 3, False),
    (600, 8, False),
    (200, 10, True),
    (499, 5, False),
    (450, 12, False),
]
""",
test="""
for order_value, distance_km, is_member in deliveries:
    fee = delivery_fee(order_value, distance_km, is_member)
    print(f"value={order_value}, km={distance_km}, member={is_member} -> fee {fee}")
"""),

S("Medium", "Indirect", "Orders Needing Follow-up",
"""
The support team only follows up on orders that are **neither successfully completed nor cancelled** —
the ones still in progress or sent back by the customer.

Return `order_id` and `status` of these orders, ordered by `order_id`.
""",
"""
SELECT order_id, status
FROM orders
WHERE status NOT IN ('delivered', 'cancelled')
ORDER BY order_id;
"""),

P("Hard", "Tricky", "Days in a Month",
"""
Write `days_in_month(year, month)` that returns how many days the given month has.

Leap-year rule: a year is a leap year if it is divisible by 4, **except** century years (divisible by 100),
which are leap years only if they are also divisible by 400.
""",
"""
def days_in_month(year, month):
    if month == 2:
        leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        return 29 if leap else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31
""",
given="""
# Billing months as 'YYYY-MM' strings
months = ["2024-02", "1900-02", "2000-02", "2025-04", "2025-01"]
""",
test="""
for ym in months:
    year, month = int(ym[:4]), int(ym[5:])
    print(ym, "->", days_in_month(year, month), "days")
"""),

S("Hard", "Tricky", "Not Referred by Customer 1",
"""
Return the `name` of every customer who was **not** referred by customer 1, ordered by `customer_id`.

Customers who were not referred by anyone must also be included.
""",
"""
SELECT name
FROM customers
WHERE referred_by <> 1 OR referred_by IS NULL
ORDER BY customer_id;
""", ref="Similar to LeetCode 584 – Find Customer Referee",
note="`referred_by <> 1` alone silently drops the NULL rows — NULL compared with anything is unknown, not true."),
])

# ============================ DAY 02 ============================
day(2, "Loops & Sorting",
    "for / while loops, range", "ORDER BY, LIMIT, DISTINCT", [
P("Easy", "Direct", "Fizz Buzz Sale Tags",
"""
For every number from 1 to `n`, create a tag:
- `"FizzBuzz"` if divisible by both 3 and 5
- `"Fizz"` if divisible by 3 only
- `"Buzz"` if divisible by 5 only
- otherwise the number itself as a string

Write `fizz_buzz(n)` that returns the list of tags.
""",
"""
def fizz_buzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
""",
given="""
# Number of shelf slots to tag
n = 15
""",
test="""
print(fizz_buzz(n))
""", ref="LeetCode 412 – Fizz Buzz"),

S("Easy", "Direct", "Unique Customer Cities",
"""
Return every distinct `city` from the `customers` table in alphabetical order.
""",
"""
SELECT DISTINCT city
FROM customers
ORDER BY city;
""", note="Notice ' Pune' sorts first — it has a leading space. We will clean this on Day 24."),

S("Easy", "Direct", "Top 3 Expensive Products",
"""
Return the `product_name` and `price` of the 3 most expensive products, highest price first.
""",
"""
SELECT product_name, price
FROM products
ORDER BY price DESC
LIMIT 3;
"""),

P("Medium", "Data-based", "Running Revenue",
"""
Given a list of daily revenues, return a list where each element is the total revenue **up to and including** that day.
""",
"""
def running_sum(revenue):
    out, total = [], 0
    for r in revenue:
        total += r
        out.append(total)
    return out
""",
given="""
# Andheri store revenue, 2025-06-01 to 2025-06-08 (from the daily_sales table)
andheri_revenue = [12000, 15000, 11000, 18000, 17500, 21000, 9000, 16000]

# A store that opened yesterday
new_store_revenue = [5000]
""",
test="""
print(running_sum(andheri_revenue))
print(running_sum(new_store_revenue))
""", ref="LeetCode 1480 – Running Sum of 1d Array"),

S("Medium", "Indirect", "Latest App Orders",
"""
The app team wants to look at the **five most recent** orders that came through their channel.
Return `order_id`, `order_date` and `status`, newest first.
""",
"""
SELECT order_id, order_date, status
FROM orders
WHERE channel = 'app'
ORDER BY order_date DESC
LIMIT 5;
"""),

P("Hard", "Situation-based", "Longest Step Streak",
"""
A fitness app stores daily step counts. Write `longest_streak(steps, goal)` that returns the length of the
**longest run of consecutive days** on which the step count was at least `goal`.
""",
"""
def longest_streak(steps, goal):
    best = current = 0
    for s in steps:
        if s >= goal:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best
""",
given="""
# Daily step counts for two users over the same days
riya_steps = [8000, 12000, 10500, 4000, 11000, 10000, 10001, 9999]
sam_steps = [500, 600]
goal = 10000
""",
test="""
print("Riya:", longest_streak(riya_steps, goal))
print("Sam:", longest_streak(sam_steps, goal))
""", ref="Similar to LeetCode 485 – Max Consecutive Ones"),

S("Hard", "Tricky", "Second Highest Salary",
"""
Return the **second highest distinct salary** from `employees` as `second_highest_salary`.

Watch out: two employees may share the same salary, and some salaries are missing.
""",
"""
SELECT DISTINCT salary AS second_highest_salary
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1 OFFSET 1;
""", ref="LeetCode 176 – Second Highest Salary"),
])

# ============================ DAY 03 ============================
day(3, "Strings & Filtering",
    "String methods, slicing", "AND / OR, IN, BETWEEN, LIKE", [
P("Easy", "Direct", "Reverse the Words",
"""
Write `reverse_words(s)` that returns the words of a sentence in reverse order, separated by a single space.
The input may have extra spaces at the start, at the end or between words.
""",
"""
def reverse_words(s):
    return " ".join(s.split()[::-1])
""",
given="""
# Raw text typed into the search box (note the extra spaces)
search_text = "  data   science is fun "
one_word = "SQL"
""",
test="""
print(repr(reverse_words(search_text)))
print(repr(reverse_words(one_word)))
""", ref="LeetCode 151 – Reverse Words in a String"),

S("Easy", "Direct", "Mid-range Products",
"""
Return `product_name` and `price` of products priced **between 200 and 1000 (both inclusive)**, ordered by price.
""",
"""
SELECT product_name, price
FROM products
WHERE price BETWEEN 200 AND 1000
ORDER BY price;
"""),

S("Easy", "Data-based", "Metro Customers",
"""
Return the `name` and `city` of customers who live in **Mumbai** or **Bengaluru**, ordered by `name`.
Use `IN`.
""",
"""
SELECT name, city
FROM customers
WHERE city IN ('Mumbai', 'Bengaluru')
ORDER BY name;
"""),

P("Medium", "Indirect", "Clean Palindrome Check",
"""
A product code is called *mirror-safe* if it reads the same forwards and backwards after removing every
character that is not a letter or digit and ignoring case.

Write `is_mirror_safe(code)` that returns `True` or `False`.
""",
"""
def is_mirror_safe(code):
    cleaned = [c.lower() for c in code if c.isalnum()]
    return cleaned == cleaned[::-1]
""",
given="""
# Product codes to check
codes = ["A man, a plan, a canal: Panama", "AB-12-ba", "race a car"]
""",
test="""
for code in codes:
    print(repr(code), "->", is_mirror_safe(code))
""", ref="LeetCode 125 – Valid Palindrome"),

S("Medium", "Situation-based", "Q1 Metro Sign-ups",
"""
Marketing is planning a thank-you campaign for customers who **signed up in Q1 2025 (January to March)**
and live in **Delhi or Mumbai**.

Return `name`, `city` and `signup_date`, ordered by `signup_date`.
""",
"""
SELECT name, city, signup_date
FROM customers
WHERE signup_date BETWEEN '2025-01-01' AND '2025-03-31'
  AND city IN ('Delhi', 'Mumbai')
ORDER BY signup_date;
""", note="Without brackets, mixing AND with OR is a common bug — `IN` keeps the logic clear."),

P("Hard", "Tricky", "Longest Common SKU Prefix",
"""
Write `common_prefix(codes)` that returns the longest prefix shared by **all** strings in the list.
Return an empty string if there is none.
""",
"""
def common_prefix(codes):
    if not codes:
        return ""
    prefix = codes[0]
    for code in codes[1:]:
        while not code.startswith(prefix):
            prefix = prefix[:-1]
    return prefix
""",
given="""
# SKU code batches from the warehouse
electronics_skus = ["ELEC-101", "ELEC-102", "ELEC-1099"]
mixed_skus = ["HOME-1", "STAT-2"]
single_sku = ["SKU"]
""",
test="""
print(repr(common_prefix(electronics_skus)))
print(repr(common_prefix(mixed_skus)))
print(repr(common_prefix(single_sku)))
""", ref="LeetCode 14 – Longest Common Prefix"),

S("Hard", "Tricky", "Invalid Emails",
"""
An email is considered valid only if it has some text, then `@`, then some text, then a `.`, then some text
(for example `name@site.com`). A missing email is also invalid.

Return `customer_id`, `name` and `email` of customers with an **invalid** email, ordered by `customer_id`.
""",
"""
SELECT customer_id, name, email
FROM customers
WHERE email IS NULL
   OR email NOT LIKE '%_@_%._%'
ORDER BY customer_id;
""", ref="Similar to LeetCode 1517 – Find Users With Valid E-Mails"),
])

# ============================ DAY 04 ============================
day(4, "Lists & NULLs",
    "Lists, list methods", "IS NULL, COALESCE, COUNT behaviour with NULL", [
P("Easy", "Direct", "Remove Duplicates, Keep Order",
"""
Write `dedupe(items)` that removes duplicates from a list but keeps the **first occurrence order**.
""",
"""
def dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
""",
given="""
# City of the customer behind each of the first 12 orders (orders + customers tables)
order_cities = ["Mumbai", "Delhi", "Mumbai", "Bengaluru", "Mumbai", "Delhi",
                "Kolkata", "Mumbai", "Chennai", "Mumbai", "Bengaluru", "Delhi"]

# Search terms typed by users (case differs)
search_terms = ["pen", "Pen", "pen"]
""",
test="""
print(dedupe(order_cities))
print(dedupe(search_terms))
"""),

S("Easy", "Direct", "Missing Salaries",
"""
Return the `name` of employees whose salary has **not been recorded**.
""",
"""
SELECT name
FROM employees
WHERE salary IS NULL;
""", note="`salary = NULL` never matches anything — always use `IS NULL`."),

P("Easy", "Data-based", "Second Largest Order Value",
"""
Write `second_largest(values)` that returns the second largest **distinct** value in the list, or `None` if it does not exist.
""",
"""
def second_largest(values):
    unique = sorted(set(values), reverse=True)
    return unique[1] if len(unique) > 1 else None
""",
given="""
# Bill value of orders 1001-1008 (quantity x unit_price, from order_items)
order_values = [2345, 2499, 1997, 1899, 2195, 698, 1294, 2399]

# A day where both orders had the same value
same_values = [300, 300]
""",
test="""
print(second_largest(order_values))
print(second_largest(same_values))
"""),

S("Medium", "Indirect", "Contact Sheet",
"""
Create a contact sheet with every customer's `name` and an `email_to_use` column.
When the email is missing, the sheet should show the text `not provided` instead.
Order by `customer_id`.
""",
"""
SELECT name, COALESCE(email, 'not provided') AS email_to_use
FROM customers
ORDER BY customer_id;
"""),

P("Medium", "Situation-based", "Push Failed Readings to the End",
"""
A sensor sends `0` when a reading fails. Write `move_zeros(readings)` that returns a **new list** with every
non-zero reading in its original order, followed by all the zeros.
""",
"""
def move_zeros(readings):
    non_zero = [r for r in readings if r != 0]
    return non_zero + [0] * (len(readings) - len(non_zero))
""",
given="""
# Temperature sensor readings (0 = failed reading)
readings = [0, 5, 0, 3, 12]
all_failed = [0, 0]
""",
test="""
print(move_zeros(readings))
print(move_zeros(all_failed))
print(readings)   # the original list must not change
""", ref="LeetCode 283 – Move Zeroes"),

P("Hard", "Tricky", "Rotate the Week",
"""
Write `rotate(nums, k)` that returns a new list rotated to the right by `k` steps.
`k` can be larger than the length of the list.
""",
"""
def rotate(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]
""",
given="""
# Weekly staff rota and two small edge cases
week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
pair = [1, 2]
single = [9]
""",
test="""
print(rotate(week, 3))
print(rotate(pair, 5))
print(rotate(single, 0))
""", ref="LeetCode 189 – Rotate Array"),

S("Hard", "Tricky", "Three Ways to Count",
"""
In one query on `employees`, return:
- `total_rows` — number of employees
- `salaries_recorded` — number of employees whose salary is known
- `distinct_salaries` — number of different salary values

Before running it, predict the three numbers. Why are they different?
""",
"""
SELECT COUNT(*)               AS total_rows,
       COUNT(salary)          AS salaries_recorded,
       COUNT(DISTINCT salary) AS distinct_salaries
FROM employees;
""", note="COUNT(*) counts rows, COUNT(col) skips NULLs, COUNT(DISTINCT col) also removes repeats."),
])

# ============================ DAY 05 ============================
day(5, "Tuples, Sets & Aggregates",
    "Tuples, sets, set operations", "COUNT, SUM, AVG, MIN, MAX", [
P("Easy", "Direct", "Customers in Both Campaigns",
"""
Write `common_customers(campaign_a, campaign_b)` that returns a **sorted list** of customer IDs present in both lists.
""",
"""
def common_customers(campaign_a, campaign_b):
    return sorted(set(campaign_a) & set(campaign_b))
""",
given="""
# customer_ids reached by two email campaigns
diwali_campaign = [5, 1, 9, 3]
newyear_campaign = [3, 7, 9, 9]

# Two small campaigns with no overlap
test_a, test_b = [1], [2]
""",
test="""
print(common_customers(diwali_campaign, newyear_campaign))
print(common_customers(test_a, test_b))
"""),

S("Easy", "Direct", "Order Counts",
"""
Return the total number of orders as `total_orders` and the number of different customers who ordered as `unique_customers`.
""",
"""
SELECT COUNT(*) AS total_orders,
       COUNT(DISTINCT customer_id) AS unique_customers
FROM orders;
"""),

S("Easy", "Data-based", "Price Summary",
"""
Return the `min_price`, `max_price` and `avg_price` (rounded to 2 decimals) of all products.
""",
"""
SELECT MIN(price) AS min_price,
       MAX(price) AS max_price,
       ROUND(AVG(price), 2) AS avg_price
FROM products;
"""),

P("Medium", "Indirect", "Coupon Used Twice?",
"""
Each time a coupon is redeemed, the customer ID is logged. Write `has_repeat(customer_ids)` that returns
`True` if any customer redeemed more than once, otherwise `False`. Try to solve it in one line.
""",
"""
def has_repeat(customer_ids):
    return len(set(customer_ids)) != len(customer_ids)
""",
given="""
# customer_id behind each order 1001-1020 (orders table)
coupon_log = [1, 2, 1, 3, 4, 2, 5, 1, 6, 4, 7, 8, 2, 10, 5, 1, 9, 10, 6, 3]

# Coupon log for a brand-new store
new_store_log = [11, 12, 3]
""",
test="""
print(has_repeat(coupon_log))
print(has_repeat(new_store_log))
""", ref="LeetCode 217 – Contains Duplicate"),

S("Medium", "Situation-based", "Line-item Revenue",
"""
Finance wants two numbers from `order_items`:
- `total_revenue` — the sum of `quantity × unit_price` over all lines
- `avg_line_value` — the average of `quantity × unit_price` per line, rounded to 2 decimals
""",
"""
SELECT SUM(quantity * unit_price) AS total_revenue,
       ROUND(AVG(quantity * unit_price), 2) AS avg_line_value
FROM order_items;
"""),

P("Hard", "Data-based", "Top Products from Raw Sales",
"""
Sales are logged as `(product, quantity)` tuples and the same product can appear many times.
Write `top_products(sales, k)` that returns the top `k` products as a list of `(product, total_quantity)` tuples,
sorted by total quantity (highest first); break ties alphabetically by product name.
""",
"""
def top_products(sales, k):
    totals = {}
    for product, qty in sales:
        totals[product] = totals.get(product, 0) + qty
    ranked = sorted(totals.items(), key=lambda t: (-t[1], t[0]))
    return ranked[:k]
""",
given="""
# (product_name, quantity) for every line of orders 1001-1008 (order_items + products tables)
sales = [
    ("Wireless Mouse", 2), ("Notebook Pack", 3), ("Mechanical Keyboard", 1),
    ("Desk Lamp", 1), ("Coffee Mug", 2), ("Laptop Stand", 1),
    ("USB-C Hub", 1), ("Gel Pen Set", 4), ("Coffee Mug", 2),
    ("Wireless Mouse", 1), ("Sticky Notes", 5), ("Mechanical Keyboard", 1),
]
""",
test="""
for product, total in top_products(sales, 3):
    print(product, total)
"""),

S("Hard", "Tricky", "Two Averages of Salary",
"""
Return two averages of employee salary, both rounded to 2 decimals:
- `avg_ignoring_nulls` — the normal average
- `avg_null_as_zero` — the average if a missing salary were treated as 0

Explain why they differ.
""",
"""
SELECT ROUND(AVG(salary), 2) AS avg_ignoring_nulls,
       ROUND(SUM(salary) * 1.0 / COUNT(*), 2) AS avg_null_as_zero
FROM employees;
""", note="AVG() skips NULLs, so it divides by 12; COUNT(*) divides by all 13 rows."),
])

# ============================ DAY 06 ============================
day(6, "Dictionaries & Grouping",
    "Dictionaries", "GROUP BY, HAVING", [
P("Easy", "Direct", "Word Frequency",
"""
Write `word_count(text)` that returns a dictionary of how many times each word appears. Ignore case.
""",
"""
def word_count(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts
""",
["word_count('Data beats opinion and data beats guesswork')"]),

S("Easy", "Direct", "Customers per City",
"""
Return each `city` with its number of customers as `customers`, highest count first; break ties alphabetically by city.
""",
"""
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
ORDER BY customers DESC, city;
"""),

S("Easy", "Data-based", "Orders by Status",
"""
Return each order `status` with the number of orders as `order_count`, ordered by `order_count` descending.
""",
"""
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY order_count DESC, status;
"""),

P("Medium", "Situation-based", "Team Lists",
"""
HR stores data as `{employee: department}`. Write `team_lists(mapping)` that returns `{department: [employees]}`
with each employee list sorted alphabetically.
""",
"""
def team_lists(mapping):
    teams = {}
    for emp, dept in mapping.items():
        teams.setdefault(dept, []).append(emp)
    return {d: sorted(names) for d, names in teams.items()}
""",
["team_lists({'Riya': 'Analytics', 'Ali': 'Sales', 'Om': 'Analytics', 'Bea': 'Sales', 'Jo': 'HR'})"]),

S("Medium", "Indirect", "Loyal Customers",
"""
A customer is called *loyal* when they have placed **more than 2 orders** (of any status).
Return `customer_id` and `order_count` for loyal customers.
""",
"""
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 2
ORDER BY customer_id;
""", ref="Similar to LeetCode 596 – Classes More Than 5 Students"),

P("Hard", "Tricky", "Group Anagrams",
"""
Write `group_anagrams(words)` that groups words which are anagrams of each other.
Return a list of groups where each group is sorted alphabetically and the groups themselves are sorted.
""",
"""
def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        groups.setdefault(key, []).append(w)
    return sorted(sorted(g) for g in groups.values())
""",
["group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])"], ref="LeetCode 49 – Group Anagrams"),

S("Hard", "Tricky", "Premium Categories",
"""
Considering **only active products**, return each `category` with `product_count` and `avg_price` (rounded to 2 decimals),
but keep only categories that have **at least 3 active products** and an average price **above 1000**.
""",
"""
SELECT category,
       COUNT(*) AS product_count,
       ROUND(AVG(price), 2) AS avg_price
FROM products
WHERE is_active = 1
GROUP BY category
HAVING COUNT(*) >= 3 AND AVG(price) > 1000;
""", note="`is_active = 1` is a row filter (WHERE); the count and average conditions are group filters (HAVING)."),
])

# ============================ DAY 07 ============================
day(7, "Week 1 Revision",
    "Mixed: strings, lists, dicts, conditions", "Mixed: filters, aggregates, GROUP BY", [
P("Easy", "Direct", "Count Vowels",
"""
Write `count_vowels(text)` that returns how many vowels (a, e, i, o, u — any case) are in the text.
""",
"""
def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")
""",
["count_vowels('Data Avengers Assemble')", "count_vowels('SQL')"]),

S("Easy", "Direct", "Discontinued Products",
"""
Return the `product_name` of every product that is **no longer active**.
""",
"""
SELECT product_name
FROM products
WHERE is_active = 0;
"""),

P("Easy", "Data-based", "Celsius to Fahrenheit",
"""
Write `to_fahrenheit(temps)` that converts a list of Celsius temperatures to Fahrenheit (F = C × 9/5 + 32),
rounded to 1 decimal.
""",
"""
def to_fahrenheit(temps):
    return [round(c * 9 / 5 + 32, 1) for c in temps]
""",
["to_fahrenheit([0, 36.6, -40, 25])"]),

S("Medium", "Situation-based", "Orders per Month",
"""
Management wants an order trend. Return each month as `month` (format `YYYY-MM`) with its number of orders as `orders`, in month order.

Hint: the first 7 characters of `order_date` give the month.
""",
"""
SELECT SUBSTR(order_date, 1, 7) AS month,
       COUNT(*) AS orders
FROM orders
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY month;
"""),

P("Medium", "Data-based", "GST Bill",
"""
Write `bill(prices, cart)` where `prices` is `{product: unit_price}` and `cart` is a list of `(product, qty)`.
Return the total bill **including 18% GST**, rounded to 2 decimals. Skip products that are not in `prices`.
""",
"""
def bill(prices, cart):
    subtotal = 0
    for product, qty in cart:
        if product in prices:
            subtotal += prices[product] * qty
    return round(subtotal * 1.18, 2)
""",
["bill({'mug': 349, 'pen': 149}, [('mug', 2), ('pen', 1), ('lamp', 3)])"]),

P("Hard", "Tricky", "Two Sum Budget",
"""
Given a list of product prices and a `budget`, return the **indices** of the two products whose prices add up
exactly to the budget. Exactly one answer exists; you may not use the same product twice. Aim for one pass with a dictionary.
""",
"""
def two_sum(prices, budget):
    seen = {}
    for i, p in enumerate(prices):
        if budget - p in seen:
            return [seen[budget - p], i]
        seen[p] = i
""",
["two_sum([2, 7, 11, 15], 9)", "two_sum([3, 2, 4], 6)", "two_sum([3, 3], 6)"], ref="LeetCode 1 – Two Sum"),

S("Hard", "Tricky", "Shared Cities",
"""
Return the cities that have **more than one** customer, with the count as `customers`.
Remove leading/trailing spaces from city names before grouping. Order by city.
""",
"""
SELECT TRIM(city) AS city, COUNT(*) AS customers
FROM customers
GROUP BY TRIM(city)
HAVING COUNT(*) > 1
ORDER BY city;
"""),
])
