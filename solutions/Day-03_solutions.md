# Day-03 — Solutions

Questions: [../Practise_Questions/Day-03/questions.md](../Practise_Questions/Day-03/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.

---

### Q1. Reverse the Words

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 151 – Reverse Words in a String

```python
def reverse_words(s):
    return " ".join(s.split()[::-1])
```

**Verified output:**

```python
>>> reverse_words('  data   science is fun ')
'fun is science data'
>>> reverse_words('SQL')
'SQL'
```

---

### Q2. Mid-range Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

```sql
SELECT product_name, price
FROM products
WHERE price BETWEEN 200 AND 1000
ORDER BY price;
```

**Output:**

| product_name | price |
|---|---|
| Notebook Pack | 249 |
| Coffee Mug | 349 |
| Water Bottle | 499 |
| Wireless Mouse | 799 |

---

### Q3. Metro Customers

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Data-based

```sql
SELECT name, city
FROM customers
WHERE city IN ('Mumbai', 'Bengaluru')
ORDER BY name;
```

**Output:**

| name | city |
|---|---|
| Aarav Mehta | Mumbai |
| Arjun Nair | Bengaluru |
| Isha Patel | Mumbai |
| Kabir Khan | Bengaluru |

---

### Q4. Clean Palindrome Check

**Level:** 🟠 Medium · **Language:** Python · **Type:** Indirect · **Practice link:** LeetCode 125 – Valid Palindrome

```python
def is_mirror_safe(code):
    cleaned = [c.lower() for c in code if c.isalnum()]
    return cleaned == cleaned[::-1]
```

**Verified output:**

```python
>>> is_mirror_safe('A man, a plan, a canal: Panama')
True
>>> is_mirror_safe('AB-12-ba')
False
>>> is_mirror_safe('race a car')
False
```

---

### Q5. Q1 Metro Sign-ups

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based

```sql
SELECT name, city, signup_date
FROM customers
WHERE signup_date BETWEEN '2025-01-01' AND '2025-03-31'
  AND city IN ('Delhi', 'Mumbai')
ORDER BY signup_date;
```

**Output:**

| name | city | signup_date |
|---|---|---|
| Aarav Mehta | Mumbai | 2025-01-05 |
| Diya Sharma | Delhi | 2025-01-12 |
| Isha Patel | Mumbai | 2025-02-14 |

> 💡 Without brackets, mixing AND with OR is a common bug — `IN` keeps the logic clear.

---

### Q6. Longest Common SKU Prefix

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 14 – Longest Common Prefix

```python
def common_prefix(codes):
    if not codes:
        return ""
    prefix = codes[0]
    for code in codes[1:]:
        while not code.startswith(prefix):
            prefix = prefix[:-1]
    return prefix
```

**Verified output:**

```python
>>> common_prefix(['ELEC-101', 'ELEC-102', 'ELEC-1099'])
'ELEC-10'
>>> common_prefix(['HOME-1', 'STAT-2'])
''
>>> common_prefix(['SKU'])
'SKU'
```

---

### Q7. Invalid Emails

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** Similar to LeetCode 1517 – Find Users With Valid E-Mails

```sql
SELECT customer_id, name, email
FROM customers
WHERE email IS NULL
   OR email NOT LIKE '%_@_%._%'
ORDER BY customer_id;
```

**Output:**

| customer_id | name | email |
|---|---|---|
| 3 | Kabir Khan | NULL |
| 7 | Arjun Nair | arjun.nair@gmail |
| 9 | Vikram Rao | NULL |

