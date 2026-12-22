# Day-06 — Answers

Questions: [Practise_Questions/Day-06/questions.md](../../Practise_Questions/Day-06/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Word Frequency

**Level:** 🟢 Easy · **Type:** Direct

```python
# Input data
text = 'Data beats opinion and data beats guesswork'

def word_count(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

print(word_count(text))
```

**Verified output:**

```text
{'data': 2, 'beats': 2, 'opinion': 1, 'and': 1, 'guesswork': 1}
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Team Lists

**Level:** 🟠 Medium · **Type:** Situation-based

```python
# Input data
mapping = {'Riya': 'Analytics', 'Ali': 'Sales', 'Om': 'Analytics', 'Bea': 'Sales', 'Jo': 'HR'}

def team_lists(mapping):
    teams = {}
    for emp, dept in mapping.items():
        teams.setdefault(dept, []).append(emp)
    return {d: sorted(names) for d, names in teams.items()}

print(team_lists(mapping))
```

**Verified output:**

```text
{'Analytics': ['Om', 'Riya'], 'Sales': ['Ali', 'Bea'], 'HR': ['Jo']}
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Group Anagrams

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 49 – Group Anagrams

```python
# Input data
words = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']

def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        groups.setdefault(key, []).append(w)
    return sorted(sorted(g) for g in groups.values())

print(group_anagrams(words))
```

**Verified output:**

```text
[['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Customers per City

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

```sql
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
ORDER BY customers DESC, city;
```

**Output:**

| city | customers |
|---|---|
| Delhi | 3 |
| Bengaluru | 2 |
| Hyderabad | 2 |
| Mumbai | 2 |
|  Pune | 1 |
| Chennai | 1 |
| Kolkata | 1 |

---

<a id="sql-2"></a>

## 🗄️ SQL-2 · Orders by Status

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY order_count DESC, status;
```

**Output:**

| status | order_count |
|---|---|
| delivered | 15 |
| cancelled | 2 |
| pending | 2 |
| returned | 1 |

---

<a id="sql-3"></a>

## 🗄️ SQL-3 · Loyal Customers

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** Similar to LeetCode 596 – Classes More Than 5 Students · **Table(s):** [`orders`](../../datasets/csv/AvengerMart_Orders.csv)

```sql
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 2
ORDER BY customer_id;
```

**Output:**

| customer_id | order_count |
|---|---|
| 1 | 4 |
| 2 | 3 |

---

<a id="sql-4"></a>

## 🗄️ SQL-4 · Premium Categories

**Level:** 🔴 Hard · **Type:** Tricky · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

```sql
SELECT category,
       COUNT(*) AS product_count,
       ROUND(AVG(price), 2) AS avg_price
FROM products
WHERE is_active = 1
GROUP BY category
HAVING COUNT(*) >= 3 AND AVG(price) > 1000;
```

**Output:**

| category | product_count | avg_price |
|---|---|---|
| Electronics | 4 | 1699.0 |

> 💡 `is_active = 1` is a row filter (WHERE); the count and average conditions are group filters (HAVING).

