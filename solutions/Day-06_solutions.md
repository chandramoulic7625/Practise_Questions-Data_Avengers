# Day-06 — Solutions

Questions: [../Practise_Questions/Day-06/questions.md](../Practise_Questions/Day-06/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Word Frequency

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

```python
def word_count(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts
```

**Verified output:**

```python
>>> word_count('Data beats opinion and data beats guesswork')
{'data': 2, 'beats': 2, 'opinion': 1, 'and': 1, 'guesswork': 1}
```

---

### Q2. Customers per City

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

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

### Q3. Orders by Status

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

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

### Q4. Team Lists

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

```python
def team_lists(mapping):
    teams = {}
    for emp, dept in mapping.items():
        teams.setdefault(dept, []).append(emp)
    return {d: sorted(names) for d, names in teams.items()}
```

**Verified output:**

```python
>>> team_lists({'Riya': 'Analytics', 'Ali': 'Sales', 'Om': 'Analytics', 'Bea': 'Sales', 'Jo': 'HR'})
{'Analytics': ['Om', 'Riya'], 'Sales': ['Ali', 'Bea'], 'HR': ['Jo']}
```

---

### Q5. Loyal Customers

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect · **Practice link:** Similar to LeetCode 596 – Classes More Than 5 Students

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

### Q6. Group Anagrams

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 49 – Group Anagrams

```python
def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        groups.setdefault(key, []).append(w)
    return sorted(sorted(g) for g in groups.values())
```

**Verified output:**

```python
>>> group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
[['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
```

---

### Q7. Premium Categories

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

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

