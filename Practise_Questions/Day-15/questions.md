# Day-15 — NumPy Arrays & Subqueries

**Python topic:** NumPy arrays, indexing, boolean masks  
**SQL topic:** Subqueries in WHERE (scalar, IN)  
**Questions:** 7 (3 Easy · 2 Medium · 2 Hard)

| # | Question | Level | Language | Type |
|---|---|---|---|---|
| Q1 | Array Shape and Mean | Easy | Python | Direct |
| Q2 | Above-average Products | Easy | SQL | Direct |
| Q3 | Students Above 75 | Easy | Python | Data-based |
| Q4 | Customers with a Cancellation | Medium | SQL | Indirect |
| Q5 | Min–Max Scaling | Medium | Python | Situation-based |
| Q6 | Top Earner per Department | Hard | SQL | Tricky |
| Q7 | Copy, Not View | Hard | Python | Tricky |

> SQL questions use the shared database in [`datasets/practice_db.sql`](../../datasets/practice_db.sql). Python questions are self-contained — copy the starter code where given.

---

### Q1. Array Shape and Mean

**Level:** 🟢 Easy · **Language:** Python · **Type:** Direct

Write `summary(temps)` that converts a list of temperatures to a NumPy array and returns a tuple
`(shape, mean)` with the mean rounded to 2 decimals (as a Python float).

**Examples:**

```python
>>> summary([31.5, 33.0, 29.8, 35.2])
((4,), 32.38)
```

---

### Q2. Above-average Products

**Level:** 🟢 Easy · **Language:** SQL · **Type:** Direct

Return `product_name` and `price` of products priced **above the average product price**, highest first.

**Expected output:**

| product_name | price |
|---|---|
| Mechanical Keyboard | 2499 |
| Laptop Stand | 1899 |
| USB-C Hub | 1599 |
| Desk Lamp | 1299 |

---

### Q3. Students Above 75

**Level:** 🟢 Easy · **Language:** Python · **Type:** Data-based

Write `above(scores, cutoff)` that returns a NumPy array of the scores strictly greater than `cutoff`, using a boolean mask.

**Examples:**

```python
>>> above([88, 72, 95, 60, 76], 75)
array([88, 95, 76])
```

---

### Q4. Customers with a Cancellation

**Level:** 🟠 Medium · **Language:** SQL · **Type:** Indirect

Return the `name` of customers who have **at least one cancelled order**. Use a subquery with `IN` (no JOIN).

**Expected output:**

| name |
|---|
| Kabir Khan |
| Rohan Das |

---

### Q5. Min–Max Scaling

**Level:** 🟠 Medium · **Language:** Python · **Type:** Situation-based

Before feeding prices to a model, they must be scaled to the 0–1 range: `(x − min) / (max − min)`.
Write `min_max_scale(values)` that returns the scaled NumPy array rounded to 2 decimals. Do not use a loop.

**Examples:**

```python
>>> min_max_scale([799, 2499, 1599, 249, 149])
array([0.28, 1.  , 0.62, 0.04, 0.  ])
```

---

### Q6. Top Earner per Department

**Level:** 🔴 Hard · **Language:** SQL · **Type:** Tricky · **Practice link:** LeetCode 184 – Department Highest Salary

Return `department_name`, `name` and `salary` of the **highest-paid employee in each department**, ordered by department.
Use a subquery (no window functions).

**Expected output:**

| department_name | name | salary |
|---|---|---|
| Analytics | Anita Desai | 150000 |
| Engineering | Farhan Sheikh | 165000 |
| Marketing | Tarun Joshi | 110000 |
| Sales | Manish Yadav | 105000 |

---

### Q7. Copy, Not View

**Level:** 🔴 Hard · **Language:** Python · **Type:** Tricky

Write `clip_negatives(arr)` that returns a **new** array where negative values are replaced by 0 —
**without changing the original array**. Return `(new_array, original_array)` to prove the original is untouched.

Hint: slicing a NumPy array gives a *view*, not a copy.

**Examples:**

```python
>>> clip_negatives(np.array([5, -2, 7, -9, 0]))
(array([5, 0, 7, 0, 0]), array([ 5, -2,  7, -9,  0]))
```

