# Day-13 — Answers

Questions: [Practise_Questions/Day-13/questions.md](../../Practise_Questions/Day-13/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Is Subsequence

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 392 – Is Subsequence

```python
# Input data
s_1 = 'sql'
t_1 = 'structured query language'
s_2 = 'axc'
t_2 = 'ahbgdc'

def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)

print(is_subsequence(s_1, t_1))
print(is_subsequence(s_2, t_2))
```

**Verified output:**

```text
True
False
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Best k-day Sales Window

**Level:** 🟠 Medium · **Type:** Data-based · **Practice link:** LeetCode 643 – Maximum Average Subarray I

```python
# Input data
sales_1 = [1, 12, -5, -6, 50, 3]
sales_2 = [12000, 15000, 11000, 18000, 17500, 21000, 9000]

def best_window(sales, k):
    window = sum(sales[:k])
    best = window
    for i in range(k, len(sales)):
        window += sales[i] - sales[i - k]
        best = max(best, window)
    return round(best / k, 2)

print(best_window(sales_1, 4))
print(best_window(sales_2, 3))
```

**Verified output:**

```text
12.75
18833.33
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Gift Pair within Budget

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 167 – Two Sum II (Input Array Is Sorted)

```python
# Input data
prices_1 = [2, 7, 11, 15]
prices_2 = [149, 249, 349, 799, 1299]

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

print(gift_pair(prices_1, 9))
print(gift_pair(prices_2, 1048))
```

**Verified output:**

```text
[1, 2]
[2, 4]
```

---

<a id="py-4"></a>

## 🐍 PY-4 · Longest Unique Streak of Characters

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 3 – Longest Substring Without Repeating Characters

```python
# Input data
s_1 = 'abcabcbb'
s_2 = 'bbbbb'
s_3 = 'pwwkew'
s_4 = ''

def longest_unique(s):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best

print(longest_unique(s_1))
print(longest_unique(s_2))
print(longest_unique(s_3))
print(longest_unique(s_4))
```

**Verified output:**

```text
3
1
3
0
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Name Formatting

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
SELECT UPPER(name) AS name_upper, LENGTH(name) AS name_length
FROM customers
ORDER BY customer_id;
```

**Output:**

| name_upper | name_length |
|---|---|
| AARAV MEHTA | 11 |
| DIYA SHARMA | 11 |
| KABIR KHAN | 10 |
| ISHA PATEL | 10 |
| ROHAN DAS | 9 |
| MEERA IYER | 10 |
| ARJUN NAIR | 10 |
| SARA ALI | 8 |
| VIKRAM RAO | 10 |
| NEHA GUPTA | 10 |
| ADITYA VERMA | 12 |
| POOJA REDDY | 11 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Email Domains

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
SELECT name, SUBSTR(email, INSTR(email, '@') + 1) AS domain
FROM customers
WHERE email IS NOT NULL
ORDER BY customer_id;
```

**Output:**

| name | domain |
|---|---|
| Aarav Mehta | gmail.com |
| Diya Sharma | yahoo.com |
| Isha Patel | gmail.com |
| Rohan Das | outlook.com |
| Meera Iyer | gmail.com |
| Arjun Nair | gmail |
| Sara Ali | yahoo.com |
| Neha Gupta | gmail.com |
| aditya verma | GMAIL.COM |
| Pooja Reddy | gmail.com |

> 💡 PostgreSQL: use `SPLIT_PART(email, '@', 2)` or `POSITION('@' IN email)` instead of INSTR.

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Fix the Names

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1667 – Fix Names in a Table · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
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
```

**Output:**

| customer_id | fixed_name | fixed_city |
|---|---|---|
| 11 | Aditya Verma | Pune |

> 💡 `||` joins strings in SQLite/PostgreSQL; in MySQL use CONCAT(). Comparisons are case-sensitive here.

