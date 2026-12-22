# Day-25 — Correlation & Funnel Analytics

| | Topic | Questions |
|---|---|---|
| 🐍 **Python** | Correlation, conversion rates, Simpson's paradox | 3 (1 Easy · 1 Medium · 1 Hard) |
| 🗄️ **SQL** | Funnel and conversion metrics in SQL | 4 (2 Easy · 1 Medium · 1 Hard) |

**Contents**

- 🐍 [PY-1 · Ad Spend vs Sales](#py-1) — Easy · Direct
- 🐍 [PY-2 · Which Channel Converts Better?](#py-2) — Medium · Indirect
- 🐍 [PY-3 · The Paradox in the A/B Test](#py-3) — Hard · Tricky
- 🗄️ [SQL-1 · Users per Funnel Step](#sql-1) — Easy · Direct
- 🗄️ [SQL-2 · Purchases per Day](#sql-2) — Easy · Data-based
- 🗄️ [SQL-3 · One-row Funnel](#sql-3) — Medium · Situation-based
- 🗄️ [SQL-4 · Cart Abandoners](#sql-4) — Hard · Tricky

---

# 🐍 Part A — Python

> **How to solve:** open a Colab / Jupyter notebook → paste the **Input** cell and run it → write your function in the next cell → paste the **Test** cell and run it → compare with the **Expected output**.

---

<a id="py-1"></a>

## 🐍 PY-1 · Ad Spend vs Sales

**Level:** 🟢 Easy · **Type:** Direct

Write `correlation(x, y)` that returns the Pearson correlation between two lists, rounded to 3 decimals (use NumPy).

**Input** — run this first:

```python
# Input data
x_1 = [10, 20, 30, 40, 50]
y_1 = [25, 41, 62, 79, 105]
x_2 = [1, 2, 3, 4]
y_2 = [8, 6, 4, 2]
```

**Test** — run this after writing your function:

```python
print(correlation(x_1, y_1))
print(correlation(x_2, y_2))
```

**Expected output:**

```text
0.997
-1.0
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Which Channel Converts Better?

**Level:** 🟠 Medium · **Type:** Indirect

Each session row has a `channel` and a `converted` flag (1/0). Write `conversion(df)` that returns the conversion
rate **in percent** per channel, rounded to 1 decimal, highest first.

**Input** — run this first:

```python
import pandas as pd
sessions = pd.DataFrame({
    "channel":   ["ads", "seo", "ads", "email", "seo", "ads", "email", "seo", "ads", "email"],
    "converted": [0, 1, 1, 1, 0, 0, 1, 1, 0, 0],
})
```

**Test** — run this after writing your function:

```python
print(conversion(sessions))
```

**Expected output:**

```text
channel
email    66.7
seo      66.7
ads      25.0
Name: converted, dtype: float64
```

---

<a id="py-3"></a>

## 🐍 PY-3 · The Paradox in the A/B Test

**Level:** 🔴 Hard · **Type:** Tricky

Design A and design B were tested on mobile and desktop users. Write `ab_rates(df)` that returns a dictionary:
`{'A': {'mobile': %, 'desktop': %, 'overall': %}, 'B': {...}}` (conversion %, 1 decimal).

Which design wins in each segment, and which wins overall? How can both be true, and which design would you ship?

**Input** — run this first:

```python
import pandas as pd
test = pd.DataFrame({
    "design":    ["A", "A", "B", "B"],
    "segment":   ["mobile", "desktop", "mobile", "desktop"],
    "users":     [87, 263, 270, 80],
    "converted": [81, 192, 234, 55],
})
```

**Test** — run this after writing your function:

```python
print(ab_rates(test))
```

**Expected output:**

```text
{'A': {'mobile': 93.1, 'desktop': 73.0, 'overall': 78.0}, 'B': {'mobile': 86.7, 'desktop': 68.8, 'overall': 82.6}}
```


---

# 🗄️ Part B — SQL

> **Database:** load [`datasets/AvengerMart_Database.sql`](../../datasets/AvengerMart_Database.sql) once (SQLite / MySQL / PostgreSQL — see [datasets/README.md](../../datasets/README.md)). Write each query, run it, and match the **Expected output** table exactly — same columns, same order.
> **CSV files** for today's tables: [AvengerMart_Web_Events.csv](../../datasets/csv/AvengerMart_Web_Events.csv)

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Users per Funnel Step

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

Return each `event_type` with the number of **distinct users** who did it as `users`, highest first.

**Expected output:**

| event_type | users |
|---|---|
| visit | 10 |
| add_to_cart | 7 |
| checkout | 5 |
| purchase | 3 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Purchases per Day

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

Return each `event_date` that had at least one purchase, with the number of purchases as `purchases`.

**Expected output:**

| event_date | purchases |
|---|---|
| 2025-06-01 | 1 |
| 2025-06-03 | 1 |
| 2025-06-05 | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · One-row Funnel

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

The growth team wants the whole funnel in **one row**: distinct users who `visited`, `carted`, `checked_out`,
`purchased`, and `visit_to_purchase_pct` (purchased ÷ visited × 100, rounded to 1 decimal).

**Expected output:**

| visited | carted | checked_out | purchased | visit_to_purchase_pct |
|---|---|---|---|---|
| 10 | 7 | 5 | 3 | 30.0 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Cart Abandoners

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`web_events`](../../datasets/csv/AvengerMart_Web_Events.csv)

Return the `user_id` of users who **added something to the cart but never purchased** (on any date).

**Expected output:**

| user_id |
|---|
| 2 |
| 3 |
| 7 |
| 10 |


---

✅ Done? Check your work in [Answers/Day-25/answers.md](../../Answers/Day-25/answers.md)

