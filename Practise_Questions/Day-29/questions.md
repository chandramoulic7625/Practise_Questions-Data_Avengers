# Day-29 — Mock Interview Day

**Python topic:** Classic interview problems (arrays, hashing, strings)  
**SQL topic:** Classic interview SQL (Nth highest, top-N, rates)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Missing Invoice Number | Easy | Python | Direct |
| Q2 | Third Highest Salary | Easy | SQL | Direct |
| Q3 | First Unique Character | Easy | Python | Data-based |
| Q4 | Top 3 Salaries per Department | Medium | SQL | Situation-based |
| Q5 | Top k Frequent Products | Medium | Python | Data-based |
| Q6 | First Orders Delivered | Hard | SQL | Situation-based |
| Q7 | Product of Everything Else | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Missing Invoice Number

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct · **Practice link:** LeetCode 268 – Missing Number

Invoice numbers `0..n` were issued, but one is missing from the list of `n` numbers. Write `missing_number(nums)`
that finds it in O(n) time and O(1) extra space.

**Examples:**

```python
>>> missing_number([3, 0, 1])
2
>>> missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1])
8
```

---

### Q2. Third Highest Salary

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct · **Practice link:** LeetCode 177 – Nth Highest Salary

Return the **third highest distinct salary** as `third_highest_salary`. Use `DENSE_RANK()`.

**Expected output:**

| third_highest_salary |
|---|
| 150000 |

---

### Q3. First Unique Character

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 387 – First Unique Character in a String

Write `first_unique(s)` that returns the index of the first character that appears exactly once, or −1.

**Examples:**

```python
>>> first_unique('leetcode')
0
>>> first_unique('loveleetcode')
2
>>> first_unique('aabb')
-1
```

---

### Q4. Top 3 Salaries per Department

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Situation-based · **Practice link:** LeetCode 185 – Department Top Three Salaries

Return `department`, `employee` and `salary` for employees whose salary is among the **top three distinct salaries**
of their department. Order by department, then salary descending, then employee.

**Expected output:**

| department | employee | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Analytics | Rahul Verma | 95000 |
| Analytics | Sneha Kulkarni | 88000 |
| Engineering | Farhan Sheikh | 165000 |
| Engineering | Karan Malhotra | 160000 |
| Engineering | Lakshmi Rao | 120000 |
| Engineering | Priya Menon | 120000 |
| Marketing | Tarun Joshi | 110000 |
| Marketing | Nikita Bose | 72000 |
| Sales | Manish Yadav | 105000 |
| Sales | Ritu Singh | 65000 |

---

### Q5. Top k Frequent Products

**Level:** 🟠 Medium · **Language:** Python · **Type:** Data-based · **Practice link:** LeetCode 347 – Top K Frequent Elements

Write `top_k(items, k)` that returns the `k` most frequent items, most frequent first (ties broken alphabetically).

**Examples:**

```python
>>> top_k(['mug', 'pen', 'mug', 'lamp', 'pen', 'mug', 'hub', 'hub'], 2)
['mug', 'hub']
```

---

### Q6. First Orders Delivered

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Situation-based · **Practice link:** Similar to LeetCode 1174 – Immediate Food Delivery II

Of all customers who have ordered, what percentage had their **first order delivered**?
Return it as `first_order_delivered_pct`, rounded to 2 decimals.

**Expected output:**

| first_order_delivered_pct |
|---|
| 90.0 |

---

### Q7. Product of Everything Else

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 238 – Product of Array Except Self

Write `except_self(nums)` that returns a list where each element is the product of all **other** elements.
Do it in O(n) **without division** (the list may contain zeros).

**Examples:**

```python
>>> except_self([1, 2, 3, 4])
[24, 12, 8, 6]
>>> except_self([-1, 1, 0, -3, 3])
[0, 0, 9, 0, 0]
```

