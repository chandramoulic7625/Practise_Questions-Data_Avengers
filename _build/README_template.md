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

{{DATASETS}}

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

{{ROADMAP}}

---

## Repository structure

```
Practise_Questions-Data_Avengers/
├── README.md                     ← you are here (roadmap)
├── Practise_Questions/
│   ├── Day-01/questions.md       ← 7 questions per day
│   ├── ...
│   └── Day-30/questions.md
├── datasets/
│   ├── AvengerMart_Database.sql           ← shared SQL database (run once)
│   ├── csv/                      ← every table as a CSV (public links for pandas)
│   └── README.md                 ← tables, columns, sample rows, public links, data quirks
├── Answers/
│   ├── Day-01/answers.md         ← reference solutions + verified output
│   └── ...
└── _build/                   ← question source files + build script (maintainers only)
```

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
