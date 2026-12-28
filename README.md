# Data Avengers Practise Ques 🦸‍♀️📊

*Daily Practice Questions for AI and Analytics from beginning to advanced.*

A **30-day, day-wise coding practice bank** for Data Science & Analytics — built to help us **regain and sharpen
Python and SQL skills** by solving real questions every day.

| | |
|---|---|
| **Duration** | 30 days (4 weeks + 2 wrap-up days) |
| **Per day** | 7 questions — 🟢 3 Easy · 🟠 2 Medium · 🔴 2 Hard |
| **Total** | 210 questions (Python + SQL every day) |
| **Pace** | Medium — about 60–90 minutes a day |
| **Focus** | Python, NumPy, pandas, statistics, SQL, analytics metrics |

---

## Question types

Every question is tagged with one of these, so you practise *reading* a problem, not just coding it:

| Type | What it looks like |
|---|---|
| **Direct** | Clearly says what to compute — warm-up and syntax recall |
| **Indirect** | Describes the business need; you decide which concept to use |
| **Situation-based** | A real workplace scenario (ops, marketing, finance, HR…) |
| **Data-based** | Work from a given dataset / sample data |
| **Tricky** | Has a trap: NULLs, ties, duplicates, integer division, mutable defaults, data leakage… |

Questions marked **Practice link** follow the same pattern as a well-known LeetCode problem — once you solve
ours, try the original on LeetCode for extra practice. All questions here are written for our own dataset.

---

## Datasets (CSV + SQL)

One shared *Avenger Mart* dataset is used all month. Every table is available as a **CSV file** (for Excel,
pandas, Google Sheets) and all tables together as one **SQL file** (for SQLite / MySQL / PostgreSQL).

| Dataset | SQL table | Rows | Columns | CSV file |
|---|---|---|---|---|
| **Customer Master** | `customers` | 12 | customer_id, name, email, city, signup_date, referred_by | [AvengerMart_Customers.csv](datasets/csv/AvengerMart_Customers.csv) |
| **Product Catalogue** | `products` | 10 | product_id, product_name, category, price, is_active | [AvengerMart_Products.csv](datasets/csv/AvengerMart_Products.csv) |
| **Orders** | `orders` | 20 | order_id, customer_id, order_date, status, channel | [AvengerMart_Orders.csv](datasets/csv/AvengerMart_Orders.csv) |
| **Order Line Items** | `order_items` | 30 | order_id, product_id, quantity, unit_price | [AvengerMart_Order_Items.csv](datasets/csv/AvengerMart_Order_Items.csv) |
| **Departments** | `departments` | 5 | department_id, department_name | [AvengerMart_Departments.csv](datasets/csv/AvengerMart_Departments.csv) |
| **Employee Directory** | `employees` | 13 | emp_id, name, department_id, manager_id, salary, hire_date, city | [AvengerMart_Employees.csv](datasets/csv/AvengerMart_Employees.csv) |
| **Website Funnel Events** | `web_events` | 27 | event_id, user_id, event_date, event_type | [AvengerMart_Web_Events.csv](datasets/csv/AvengerMart_Web_Events.csv) |
| **Daily Store Sales** | `daily_sales` | 16 | sale_date, store, revenue | [AvengerMart_Daily_Store_Sales.csv](datasets/csv/AvengerMart_Daily_Store_Sales.csv) |
| **User Logins** | `user_logins` | 15 | login_id, user_id, login_date | [AvengerMart_User_Logins.csv](datasets/csv/AvengerMart_User_Logins.csv) |

**All tables in one SQL file:** [AvengerMart_Database.sql](datasets/AvengerMart_Database.sql) · **Everything in one download:** [AvengerMart_Datasets.zip](datasets/AvengerMart_Datasets.zip) (9 CSVs + SQL file + data guide)

Load a CSV straight into pandas (works once the repo is public):

```python
import pandas as pd
BASE = "https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv"
orders = pd.read_csv(f"{BASE}/AvengerMart_Orders.csv")
```

Full details — sample rows, data quirks, load commands: [datasets/README.md](datasets/README.md).

---

## How to use this repo

1. **Set up the database once** — load [`datasets/AvengerMart_Database.sql`](datasets/AvengerMart_Database.sql)
   (see [datasets/README.md](datasets/README.md) for SQLite / MySQL / PostgreSQL / online options).
   Prefer pandas? Every table is also a public CSV, e.g.
   `pd.read_csv("https://raw.githubusercontent.com/chandramoulic7625/Practise_Questions-Data_Avengers/main/datasets/csv/AvengerMart_Orders.csv")`.
2. **Open today's folder** — e.g. [`Practise_Questions/Day-01/questions.md`](Practise_Questions/Day-01/questions.md).
3. **Solve all 7 questions** before looking anywhere else. Python: Google Colab or Jupyter. SQL: any client.
4. **Compare** your output with the *Expected output* / *Examples* given under each question.
5. **Only then** check [`Answers/`](Answers/) (same day folders) — every answer there was actually run, and its output is shown.
6. **Push your work** to your own repo (suggested layout below) and share the link in the thread.

### Suggested layout for your own solutions repo

```
YourName_DailyPractice/
├── README.md
├── Day-01/
│   ├── Python/solutions.ipynb
│   └── SQL/solutions.sql
├── Day-02/
│   └── ...
```

---

## 30-day roadmap

| Day | Theme | Python | SQL |
|---|---|---|---|
| **Week 1 — Python & SQL foundations** | | | |
| [Day-01](Practise_Questions/Day-01/questions.md) | Warm-up: Conditions & Basic SELECT | Variables, operators, if-elif-else | SELECT, WHERE, NULL comparisons |
| [Day-02](Practise_Questions/Day-02/questions.md) | Loops & Sorting | for / while loops, range | ORDER BY, LIMIT, DISTINCT |
| [Day-03](Practise_Questions/Day-03/questions.md) | Strings & Filtering | String methods, slicing | AND / OR, IN, BETWEEN, LIKE |
| [Day-04](Practise_Questions/Day-04/questions.md) | Lists & NULLs | Lists, list methods | IS NULL, COALESCE, COUNT behaviour with NULL |
| [Day-05](Practise_Questions/Day-05/questions.md) | Tuples, Sets & Aggregates | Tuples, sets, set operations | COUNT, SUM, AVG, MIN, MAX |
| [Day-06](Practise_Questions/Day-06/questions.md) | Dictionaries & Grouping | Dictionaries | GROUP BY, HAVING |
| [Day-07](Practise_Questions/Day-07/questions.md) | Week 1 Revision | Mixed: strings, lists, dicts, conditions | Mixed: filters, aggregates, GROUP BY |
| **Week 2 — Functions, files, OOP & joins** | | | |
| [Day-08](Practise_Questions/Day-08/questions.md) | Functions & INNER JOIN | Functions, default arguments, *args | INNER JOIN (2 and 3 tables) |
| [Day-09](Practise_Questions/Day-09/questions.md) | Comprehensions & LEFT JOIN | List/dict comprehensions, lambda, sorted with key | LEFT JOIN, anti-join (IS NULL) |
| [Day-10](Practise_Questions/Day-10/questions.md) | Error Handling & SELF JOIN | try / except, catching specific errors, raising errors | SELF JOIN |
| [Day-11](Practise_Questions/Day-11/questions.md) | Files & Multi-table Joins | Reading CSV and JSON files | Joining 3+ tables, joins with filters |
| [Day-12](Practise_Questions/Day-12/questions.md) | OOP & CASE WHEN | Classes, objects, methods, attributes | CASE WHEN, conditional logic in SQL |
| [Day-13](Practise_Questions/Day-13/questions.md) | Two Pointers & String Functions | Two pointers, sliding window | UPPER, LOWER, LENGTH, SUBSTR, INSTR, TRIM, concatenation |
| [Day-14](Practise_Questions/Day-14/questions.md) | Week 2 Revision | Mixed: functions, comprehensions, errors, algorithms | Mixed: joins, CASE, string functions |
| **Week 3 — NumPy, pandas & advanced SQL** | | | |
| [Day-15](Practise_Questions/Day-15/questions.md) | NumPy Arrays & Subqueries | NumPy arrays, indexing, boolean masks | Subqueries in WHERE (scalar, IN) |
| [Day-16](Practise_Questions/Day-16/questions.md) | NumPy Operations & Advanced Subqueries | Vectorised maths, reshape, broadcasting, argmax | Subqueries in FROM, correlated subqueries, EXISTS / NOT EXISTS |
| [Day-17](Practise_Questions/Day-17/questions.md) | pandas Basics & CTEs | DataFrame creation, selection with loc, nlargest | Common Table Expressions (WITH) |
| [Day-18](Practise_Questions/Day-18/questions.md) | Data Cleaning & Dates | pandas cleaning: duplicates, missing values, types, strings | Date filters and date arithmetic |
| [Day-19](Practise_Questions/Day-19/questions.md) | groupby & Ranking Windows | groupby, agg, value_counts, transform | ROW_NUMBER, RANK, DENSE_RANK |
| [Day-20](Practise_Questions/Day-20/questions.md) | Merging & LAG / LEAD | concat, merge (inner / left / indicator) | LAG, LEAD, day-over-day change |
| [Day-21](Practise_Questions/Day-21/questions.md) | Week 3 Revision | Mixed: NumPy, pandas cleaning / groupby / merge | Mixed: subqueries, CTEs, windows |
| **Week 4 — Analytics, statistics & capstone** | | | |
| [Day-22](Practise_Questions/Day-22/questions.md) | Reshaping & Running Totals | melt, pivot, pivot_table, np.select | Running totals and moving averages (window frames) |
| [Day-23](Practise_Questions/Day-23/questions.md) | Dates in pandas & Set Operations | to_datetime, .dt accessor, date differences, resample | UNION, UNION ALL, INTERSECT |
| [Day-24](Practise_Questions/Day-24/questions.md) | Descriptive Statistics & SQL Cleaning | mean / median / mode, percentiles, IQR and z-score outliers | TRIM, LOWER, CAST, integer division, duplicate removal |
| [Day-25](Practise_Questions/Day-25/questions.md) | Correlation & Funnel Analytics | Correlation, conversion rates, Simpson's paradox | Funnel and conversion metrics in SQL |
| [Day-26](Practise_Questions/Day-26/questions.md) | Visual-ready Data & Growth Metrics | Preparing data for charts (matplotlib), histograms, indexing to 100 | Monthly revenue, month-over-month growth, signup cohorts |
| [Day-27](Practise_Questions/Day-27/questions.md) | EDA & Advanced Window Patterns | Exploratory data analysis: missing values, cardinality, segment comparison | Top-N per group, gaps and islands |
| [Day-28](Practise_Questions/Day-28/questions.md) | Feature Engineering & Pivoting in SQL | One-hot / ordinal encoding, binning, train–test leakage | Conditional aggregation, building feature tables, pivoting |
| [Day-29](Practise_Questions/Day-29/questions.md) | Mock Interview Day | Classic interview problems (arrays, hashing, strings) | Classic interview SQL (Nth highest, top-N, rates) |
| [Day-30](Practise_Questions/Day-30/questions.md) | Capstone: End-to-End Analysis | pandas analysis pipeline and insight writing | Business KPIs: RFM, repeat purchase rate |

---

## Repository structure

```
Practise_Questions-Data_Avengers/
├── README.md                                  ← you are here: roadmap and how-to
├── Practise_Questions/                        ← the questions, one folder per day
│   ├── Day-01/
│   │   └── questions.md                       ← 7 questions: Part A Python, Part B SQL
│   ├── ...                                    ← Day-02 to Day-29, same layout
│   └── Day-30/
│       └── questions.md
├── Answers/                                   ← the solutions, same day folders
│   ├── Day-01/
│   │   └── answers.md                         ← reference solutions + verified output
│   ├── ...                                    ← Day-02 to Day-29, same layout
│   └── Day-30/
│       └── answers.md
├── datasets/                                  ← the Avenger Mart data used all month
│   ├── README.md                              ← tables, columns, sample rows, load commands
│   ├── AvengerMart_Database.sql               ← all 9 tables in one SQL file (run once)
│   ├── AvengerMart_Datasets.zip               ← CSVs + SQL file + data guide in one download
│   └── csv/                                   ← one CSV per table
│       ├── AvengerMart_Customers.csv
│       ├── AvengerMart_Daily_Store_Sales.csv
│       ├── AvengerMart_Departments.csv
│       ├── AvengerMart_Employees.csv
│       ├── AvengerMart_Order_Items.csv
│       ├── AvengerMart_Orders.csv
│       ├── AvengerMart_Products.csv
│       ├── AvengerMart_User_Logins.csv
│       └── AvengerMart_Web_Events.csv
├── _build/                                    ← maintainers only
│   ├── README_template.md                     ← source of this README
│   ├── build.py                               ← regenerates questions, answers, datasets, READMEs
│   ├── qbank.py                               ← helpers used by the week files
│   └── week1.py ... week4.py                  ← question source files
└── .gitignore
```

| Folder | Open it when you want to |
|---|---|
| [`Practise_Questions/`](Practise_Questions/) | Solve the day's 7 questions |
| [`Answers/`](Answers/) | Check your work after trying every question |
| [`datasets/`](datasets/) | Download the data or see what each table contains |
| [`_build/`](_build/) | Edit or add questions (maintainers only) |

## Ground rules

- Try every question **on your own first** — no AI tools while solving.
- Stuck for more than 15 minutes? Write down what you tried, then peek at the solution, then redo it from scratch.
- Missed a day? Catch up in order — later days build on earlier ones.
- Revision days (7, 14, 21) and the mock interview (Day 29) are the best checkpoints of how much you've regained.

---

### For maintainers

Questions live in `_build/week1.py` … `week4.py`. After editing, regenerate everything (questions, answers,
READMEs) — every expected output is produced by actually running the reference solutions:

```bash
cd _build
python build.py        # needs pandas and numpy
```
