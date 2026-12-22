# Day-03 — Answers

Questions: [Practise_Questions/Day-03/questions.md](../../Practise_Questions/Day-03/questions.md)

> Try every question yourself first. All outputs below were produced by actually running these solutions.


---

# 🐍 Part A — Python

---

<a id="py-1"></a>

## 🐍 PY-1 · Reverse the Words

**Level:** 🟢 Easy · **Type:** Direct · **Practice link:** LeetCode 151 – Reverse Words in a String

```python
# Raw text typed into the search box (note the extra spaces)
search_text = "  data   science is fun "
one_word = "SQL"

def reverse_words(s):
    return " ".join(s.split()[::-1])

print(repr(reverse_words(search_text)))
print(repr(reverse_words(one_word)))
```

**Verified output:**

```text
'fun is science data'
'SQL'
```

---

<a id="py-2"></a>

## 🐍 PY-2 · Clean Palindrome Check

**Level:** 🟠 Medium · **Type:** Indirect · **Practice link:** LeetCode 125 – Valid Palindrome

```python
# Product codes to check
codes = ["A man, a plan, a canal: Panama", "AB-12-ba", "race a car"]

def is_mirror_safe(code):
    cleaned = [c.lower() for c in code if c.isalnum()]
    return cleaned == cleaned[::-1]

for code in codes:
    print(repr(code), "->", is_mirror_safe(code))
```

**Verified output:**

```text
'A man, a plan, a canal: Panama' -> True
'AB-12-ba' -> False
'race a car' -> False
```

---

<a id="py-3"></a>

## 🐍 PY-3 · Longest Common SKU Prefix

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** LeetCode 14 – Longest Common Prefix

```python
# SKU code batches from the warehouse
electronics_skus = ["ELEC-101", "ELEC-102", "ELEC-1099"]
mixed_skus = ["HOME-1", "STAT-2"]
single_sku = ["SKU"]

def common_prefix(codes):
    if not codes:
        return ""
    prefix = codes[0]
    for code in codes[1:]:
        while not code.startswith(prefix):
            prefix = prefix[:-1]
    return prefix

print(repr(common_prefix(electronics_skus)))
print(repr(common_prefix(mixed_skus)))
print(repr(common_prefix(single_sku)))
```

**Verified output:**

```text
'ELEC-10'
''
'SKU'
```


---

# 🗄️ Part B — SQL

---

<a id="sql-1"></a>

## 🗄️ SQL-1 · Mid-range Products

**Level:** 🟢 Easy · **Type:** Direct · **Table(s):** [`products`](../../datasets/csv/AvengerMart_Products.csv)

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

<a id="sql-2"></a>

## 🗄️ SQL-2 · Metro Customers

**Level:** 🟢 Easy · **Type:** Data-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

<a id="sql-3"></a>

## 🗄️ SQL-3 · Q1 Metro Sign-ups

**Level:** 🟠 Medium · **Type:** Situation-based · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

<a id="sql-4"></a>

## 🗄️ SQL-4 · Invalid Emails

**Level:** 🔴 Hard · **Type:** Tricky · **Practice link:** Similar to LeetCode 1517 – Find Users With Valid E-Mails · **Table(s):** [`customers`](../../datasets/csv/AvengerMart_Customers.csv)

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

