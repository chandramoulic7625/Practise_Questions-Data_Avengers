# Day-04 — Lists & NULLs

**Python topic:** Lists, list methods  
**SQL topic:** IS NULL, COALESCE, COUNT behaviour with NULL  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Remove Duplicates, Keep Order | Easy | Python | Direct |
| Q2 | Missing Salaries | Easy | SQL | Direct |
| Q3 | Second Largest Order Value | Easy | Python | Data-based |
| Q4 | Contact Sheet | Medium | SQL | Indirect |
| Q5 | Push Failed Readings to the End | Medium | Python | Situation-based |
| Q6 | Rotate the Week | Hard | Python | Tricky |
| Q7 | Three Ways to Count | Hard | SQL | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Remove Duplicates, Keep Order

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `dedupe(items)` that removes duplicates from a list but keeps the **first occurrence order**.

**Examples:**

```python
>>> dedupe([3, 1, 3, 2, 1])
[3, 1, 2]
>>> dedupe(['pen', 'Pen', 'pen'])
['pen', 'Pen']
```

---

### Q2. Missing Salaries

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return the `name` of employees whose salary has **not been recorded**.

**Expected output:**

| name |
|---|
| Deepak Jain |

---

### Q3. Second Largest Order Value

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `second_largest(values)` that returns the second largest **distinct** value in the list, or `None` if it does not exist.

**Examples:**

```python
>>> second_largest([1200, 450, 1200, 900])
900
>>> second_largest([300, 300])
None
```

---

### Q4. Contact Sheet

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

Create a contact sheet with every customer's `name` and an `email_to_use` column.
When the email is missing, the sheet should show the text `not provided` instead.
Order by `customer_id`.

**Expected output:**

| name | email_to_use |
|---|---|
| Aarav Mehta | aarav@gmail.com |
| Diya Sharma | diya.sharma@yahoo.com |
| Kabir Khan | not provided |
| Isha Patel | isha@gmail.com |
| Rohan Das | rohan.das@outlook.com |
| Meera Iyer | meera@gmail.com |
| Arjun Nair | arjun.nair@gmail |
| Sara Ali | sara@yahoo.com |
| Vikram Rao | not provided |
| Neha Gupta | neha.gupta@gmail.com |
| aditya verma | ADITYA@GMAIL.COM |
| Pooja Reddy | pooja@gmail.com |

---

### Q5. Push Failed Readings to the End

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based · **Practice link:** LeetCode 283 – Move Zeroes

A sensor sends `0` when a reading fails. Write `move_zeros(readings)` that returns a **new list** with every
non-zero reading in its original order, followed by all the zeros.

**Examples:**

```python
>>> move_zeros([0, 5, 0, 3, 12])
[5, 3, 12, 0, 0]
>>> move_zeros([0, 0])
[0, 0]
```

---

### Q6. Rotate the Week

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky · **Practice link:** LeetCode 189 – Rotate Array

Write `rotate(nums, k)` that returns a new list rotated to the right by `k` steps.
`k` can be larger than the length of the list.

**Examples:**

```python
>>> rotate([1, 2, 3, 4, 5, 6, 7], 3)
[5, 6, 7, 1, 2, 3, 4]
>>> rotate([1, 2], 5)
[2, 1]
>>> rotate([9], 0)
[9]
```

---

### Q7. Three Ways to Count

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky

In one query on `employees`, return:
- `total_rows` — number of employees
- `salaries_recorded` — number of employees whose salary is known
- `distinct_salaries` — number of different salary values

Before running it, predict the three numbers. Why are they different?

**Expected output:**

| total_rows | salaries_recorded | distinct_salaries |
|---|---|---|
| 13 | 12 | 11 |

