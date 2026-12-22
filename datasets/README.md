# Practice Database

All SQL questions use **one shared dataset**: [`practice_db.sql`](practice_db.sql) — a small *Avenger Mart* e-commerce + HR database. Load it once and reuse it every day.

## Load it

```bash
# SQLite (no install needed on macOS / most Linux)
sqlite3 avenger_mart.db < datasets/practice_db.sql

# MySQL 8+
mysql -u <user> -p <database> < datasets/practice_db.sql

# PostgreSQL
psql -d <database> -f datasets/practice_db.sql
```

## Public download links

Every file below is public — open it in a browser, `wget`/`curl` it, or read it straight into pandas.

- Full database (SQL): [https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/practice_db.sql](https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/practice_db.sql)
- One CSV per table: see the links under each table below (folder [`csv/`](csv/)).

```python
import pandas as pd
BASE = "https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv"
orders = pd.read_csv(f"{BASE}/orders.csv")
customers = pd.read_csv(f"{BASE}/customers.csv")
```

```bash
# download the SQL file and load it into SQLite
curl -O https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/practice_db.sql
sqlite3 avenger_mart.db < practice_db.sql
```

Online, no install: paste the file into [sqliteonline.com](https://sqliteonline.com) or [DB Fiddle](https://www.db-fiddle.com).

> Expected outputs in this repo were generated with **SQLite 3**. Where MySQL / PostgreSQL syntax differs (dates, string concatenation, INSTR), the solution file gives the equivalent.

## Tables

### `customers` — 12 rows

`customer_id`, `name`, `email`, `city`, `signup_date`, `referred_by`

CSV: [csv/customers.csv](csv/customers.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/customers.csv

Sample rows:

| customer_id | name | email | city | signup_date | referred_by |
|---|---|---|---|---|---|
| 1 | Aarav Mehta | aarav@gmail.com | Mumbai | 2025-01-05 | NULL |
| 2 | Diya Sharma | diya.sharma@yahoo.com | Delhi | 2025-01-12 | 1 |
| 3 | Kabir Khan | NULL | Bengaluru | 2025-02-03 | 1 |

### `products` — 10 rows

`product_id`, `product_name`, `category`, `price`, `is_active`

CSV: [csv/products.csv](csv/products.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/products.csv

Sample rows:

| product_id | product_name | category | price | is_active |
|---|---|---|---|---|
| 101 | Wireless Mouse | Electronics | 799 | 1 |
| 102 | Mechanical Keyboard | Electronics | 2499 | 1 |
| 103 | USB-C Hub | Electronics | 1599 | 1 |

### `orders` — 20 rows

`order_id`, `customer_id`, `order_date`, `status`, `channel`

CSV: [csv/orders.csv](csv/orders.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/orders.csv

Sample rows:

| order_id | customer_id | order_date | status | channel |
|---|---|---|---|---|
| 1001 | 1 | 2025-01-10 | delivered | app |
| 1002 | 2 | 2025-01-15 | delivered | web |
| 1003 | 1 | 2025-02-02 | delivered | app |

### `order_items` — 30 rows

`order_id`, `product_id`, `quantity`, `unit_price`

CSV: [csv/order_items.csv](csv/order_items.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/order_items.csv

Sample rows:

| order_id | product_id | quantity | unit_price |
|---|---|---|---|
| 1001 | 101 | 2 | 799 |
| 1001 | 104 | 3 | 249 |
| 1002 | 102 | 1 | 2499 |

### `departments` — 5 rows

`department_id`, `department_name`

CSV: [csv/departments.csv](csv/departments.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/departments.csv

Sample rows:

| department_id | department_name |
|---|---|
| 1 | Analytics |
| 2 | Engineering |
| 3 | Marketing |

### `employees` — 13 rows

`emp_id`, `name`, `department_id`, `manager_id`, `salary`, `hire_date`, `city`

CSV: [csv/employees.csv](csv/employees.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/employees.csv

Sample rows:

| emp_id | name | department_id | manager_id | salary | hire_date | city |
|---|---|---|---|---|---|---|
| 1 | Anita Desai | 1 | NULL | 150000 | 2019-03-01 | Mumbai |
| 2 | Rahul Verma | 1 | 1 | 95000 | 2021-06-15 | Mumbai |
| 3 | Sneha Kulkarni | 1 | 1 | 88000 | 2022-01-10 | Pune |

### `web_events` — 27 rows

`event_id`, `user_id`, `event_date`, `event_type`

CSV: [csv/web_events.csv](csv/web_events.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/web_events.csv

Sample rows:

| event_id | user_id | event_date | event_type |
|---|---|---|---|
| 1 | 1 | 2025-06-01 | visit |
| 2 | 1 | 2025-06-01 | add_to_cart |
| 3 | 1 | 2025-06-01 | checkout |

### `daily_sales` — 16 rows

`sale_date`, `store`, `revenue`

CSV: [csv/daily_sales.csv](csv/daily_sales.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/daily_sales.csv

Sample rows:

| sale_date | store | revenue |
|---|---|---|
| 2025-06-01 | Andheri | 12000 |
| 2025-06-01 | Koramangala | 9000 |
| 2025-06-02 | Andheri | 15000 |

### `user_logins` — 15 rows

`login_id`, `user_id`, `login_date`

CSV: [csv/user_logins.csv](csv/user_logins.csv) · public link: https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/user_logins.csv

Sample rows:

| login_id | user_id | login_date |
|---|---|---|
| 1 | 1 | 2025-06-01 |
| 2 | 1 | 2025-06-02 |
| 3 | 1 | 2025-06-03 |

## Deliberate data quirks (used in tricky questions)

- `customers`: two missing emails, one invalid email (`arjun.nair@gmail`), one upper-case email, one lower-case name (`aditya verma`) and one city with a leading space (`' Pune'`).
- `employees`: Deepak has no salary (NULL); Ayesha has no department (NULL); two people share a salary of 120000.
- `departments`: Finance has no employees.
- `products`: Water Bottle is inactive and never sold; order lines can be sold below list price.
- `customers` 11 and 12 have never ordered.
- `user_logins`: user 5 has a duplicate login row.
