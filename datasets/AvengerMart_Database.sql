-- =====================================================================
-- Data Avengers Practise Ques — shared practice database
-- One small "Avenger Mart" e-commerce + HR dataset used by every SQL
-- question in this repository (Day 01 – Day 30).
--
-- Works as-is in SQLite, MySQL 8+ and PostgreSQL.
-- Dates are stored as 'YYYY-MM-DD' text so they compare and sort correctly.
-- Run this file once, then reuse the tables for all days.
-- =====================================================================

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;
DROP TABLE IF EXISTS web_events;
DROP TABLE IF EXISTS daily_sales;
DROP TABLE IF EXISTS user_logins;

-- ---------------------------------------------------------------------
-- customers : who buys from Avenger Mart
-- referred_by = customer_id of the person who referred them (NULL = none)
-- Some rows are deliberately messy (NULL / invalid email, lowercase name,
-- a city with a leading space) for the data-cleaning questions.
-- ---------------------------------------------------------------------
CREATE TABLE customers (
    customer_id  INT PRIMARY KEY,
    name         VARCHAR(50),
    email        VARCHAR(80),
    city         VARCHAR(40),
    signup_date  VARCHAR(10),
    referred_by  INT
);

INSERT INTO customers VALUES
(1,  'Aarav Mehta',   'aarav@gmail.com',        'Mumbai',    '2025-01-05', NULL),
(2,  'Diya Sharma',   'diya.sharma@yahoo.com',  'Delhi',     '2025-01-12', 1),
(3,  'Kabir Khan',    NULL,                     'Bengaluru', '2025-02-03', 1),
(4,  'Isha Patel',    'isha@gmail.com',         'Mumbai',    '2025-02-14', NULL),
(5,  'Rohan Das',     'rohan.das@outlook.com',  'Kolkata',   '2025-03-01', 2),
(6,  'Meera Iyer',    'meera@gmail.com',        'Chennai',   '2025-03-09', NULL),
(7,  'Arjun Nair',    'arjun.nair@gmail',       'Bengaluru', '2025-03-20', 4),
(8,  'Sara Ali',      'sara@yahoo.com',         'Delhi',     '2025-04-02', NULL),
(9,  'Vikram Rao',    NULL,                     'Hyderabad', '2025-04-18', 6),
(10, 'Neha Gupta',    'neha.gupta@gmail.com',   'Delhi',     '2025-05-05', 2),
(11, 'aditya verma',  'ADITYA@GMAIL.COM',       ' Pune',     '2025-05-21', NULL),
(12, 'Pooja Reddy',   'pooja@gmail.com',        'Hyderabad', '2025-06-02', NULL);

-- ---------------------------------------------------------------------
-- products : catalogue (is_active = 0 means discontinued)
-- ---------------------------------------------------------------------
CREATE TABLE products (
    product_id    INT PRIMARY KEY,
    product_name  VARCHAR(50),
    category      VARCHAR(30),
    price         INT,
    is_active     INT
);

INSERT INTO products VALUES
(101, 'Wireless Mouse',      'Electronics', 799,  1),
(102, 'Mechanical Keyboard', 'Electronics', 2499, 1),
(103, 'USB-C Hub',           'Electronics', 1599, 1),
(104, 'Notebook Pack',       'Stationery',  249,  1),
(105, 'Gel Pen Set',         'Stationery',  149,  1),
(106, 'Desk Lamp',           'Home',        1299, 1),
(107, 'Coffee Mug',          'Home',        349,  1),
(108, 'Water Bottle',        'Home',        499,  0),
(109, 'Laptop Stand',        'Electronics', 1899, 1),
(110, 'Sticky Notes',        'Stationery',  99,   1);

-- ---------------------------------------------------------------------
-- orders : one row per order
-- status  : delivered / cancelled / returned / pending
-- channel : app / web
-- ---------------------------------------------------------------------
CREATE TABLE orders (
    order_id     INT PRIMARY KEY,
    customer_id  INT,
    order_date   VARCHAR(10),
    status       VARCHAR(15),
    channel      VARCHAR(10)
);

INSERT INTO orders VALUES
(1001, 1,  '2025-01-10', 'delivered', 'app'),
(1002, 2,  '2025-01-15', 'delivered', 'web'),
(1003, 1,  '2025-02-02', 'delivered', 'app'),
(1004, 3,  '2025-02-10', 'cancelled', 'web'),
(1005, 4,  '2025-02-20', 'delivered', 'app'),
(1006, 2,  '2025-03-05', 'returned',  'web'),
(1007, 5,  '2025-03-08', 'delivered', 'app'),
(1008, 1,  '2025-03-15', 'delivered', 'web'),
(1009, 6,  '2025-03-22', 'delivered', 'app'),
(1010, 4,  '2025-04-01', 'pending',   'app'),
(1011, 7,  '2025-04-05', 'delivered', 'web'),
(1012, 8,  '2025-04-12', 'delivered', 'app'),
(1013, 2,  '2025-04-20', 'delivered', 'app'),
(1014, 10, '2025-05-10', 'delivered', 'web'),
(1015, 5,  '2025-05-15', 'cancelled', 'app'),
(1016, 1,  '2025-05-28', 'delivered', 'app'),
(1017, 9,  '2025-06-03', 'delivered', 'web'),
(1018, 10, '2025-06-10', 'delivered', 'app'),
(1019, 6,  '2025-06-18', 'pending',   'web'),
(1020, 3,  '2025-06-25', 'delivered', 'app');

-- ---------------------------------------------------------------------
-- order_items : products inside each order
-- unit_price is the price actually charged (can differ from list price)
-- ---------------------------------------------------------------------
CREATE TABLE order_items (
    order_id    INT,
    product_id  INT,
    quantity    INT,
    unit_price  INT
);

INSERT INTO order_items VALUES
(1001, 101, 2, 799),  (1001, 104, 3, 249),
(1002, 102, 1, 2499),
(1003, 106, 1, 1299), (1003, 107, 2, 349),
(1004, 109, 1, 1899),
(1005, 103, 1, 1599), (1005, 105, 4, 149),
(1006, 107, 2, 349),
(1007, 101, 1, 799),  (1007, 110, 5, 99),
(1008, 102, 1, 2399),
(1009, 104, 10, 249), (1009, 105, 2, 149),
(1010, 106, 1, 1299),
(1011, 109, 1, 1899), (1011, 101, 1, 799),
(1012, 107, 6, 349),
(1013, 103, 2, 1599),
(1014, 102, 1, 2499), (1014, 110, 3, 99),
(1015, 106, 2, 1299),
(1016, 101, 1, 749),  (1016, 104, 2, 249),
(1017, 109, 1, 1799),
(1018, 105, 3, 149),  (1018, 107, 1, 349),
(1019, 103, 1, 1599),
(1020, 102, 1, 2499), (1020, 106, 1, 1299);

-- ---------------------------------------------------------------------
-- departments / employees : HR data
-- manager_id points to another emp_id (NULL = department head)
-- Deepak has no salary recorded; Ayesha has no department yet.
-- ---------------------------------------------------------------------
CREATE TABLE departments (
    department_id    INT PRIMARY KEY,
    department_name  VARCHAR(30)
);

INSERT INTO departments VALUES
(1, 'Analytics'),
(2, 'Engineering'),
(3, 'Marketing'),
(4, 'Sales'),
(5, 'Finance');

CREATE TABLE employees (
    emp_id         INT PRIMARY KEY,
    name           VARCHAR(50),
    department_id  INT,
    manager_id     INT,
    salary         INT,
    hire_date      VARCHAR(10),
    city           VARCHAR(40)
);

INSERT INTO employees VALUES
(1,  'Anita Desai',     1,    NULL, 150000, '2019-03-01', 'Mumbai'),
(2,  'Rahul Verma',     1,    1,    95000,  '2021-06-15', 'Mumbai'),
(3,  'Sneha Kulkarni',  1,    1,    88000,  '2022-01-10', 'Pune'),
(4,  'Karan Malhotra',  2,    NULL, 160000, '2018-07-23', 'Bengaluru'),
(5,  'Priya Menon',     2,    4,    120000, '2020-11-02', 'Bengaluru'),
(6,  'Farhan Sheikh',   2,    4,    165000, '2021-04-19', 'Hyderabad'),
(7,  'Lakshmi Rao',     2,    5,    120000, '2023-02-01', 'Bengaluru'),
(8,  'Tarun Joshi',     3,    NULL, 110000, '2019-09-09', 'Delhi'),
(9,  'Nikita Bose',     3,    8,    72000,  '2022-08-16', 'Kolkata'),
(10, 'Manish Yadav',    4,    NULL, 105000, '2020-01-20', 'Delhi'),
(11, 'Ritu Singh',      4,    10,   65000,  '2023-05-05', 'Delhi'),
(12, 'Deepak Jain',     4,    10,   NULL,   '2024-03-11', 'Jaipur'),
(13, 'Ayesha Siddiqui', NULL, 1,    78000,  '2024-06-01', 'Mumbai');

-- ---------------------------------------------------------------------
-- web_events : website / app funnel events (user_id = customer_id)
-- event_type : visit -> add_to_cart -> checkout -> purchase
-- ---------------------------------------------------------------------
CREATE TABLE web_events (
    event_id    INT PRIMARY KEY,
    user_id     INT,
    event_date  VARCHAR(10),
    event_type  VARCHAR(20)
);

INSERT INTO web_events VALUES
(1,  1,  '2025-06-01', 'visit'),
(2,  1,  '2025-06-01', 'add_to_cart'),
(3,  1,  '2025-06-01', 'checkout'),
(4,  1,  '2025-06-01', 'purchase'),
(5,  2,  '2025-06-01', 'visit'),
(6,  2,  '2025-06-02', 'add_to_cart'),
(7,  3,  '2025-06-02', 'visit'),
(8,  3,  '2025-06-02', 'add_to_cart'),
(9,  3,  '2025-06-02', 'checkout'),
(10, 4,  '2025-06-02', 'visit'),
(11, 5,  '2025-06-03', 'visit'),
(12, 5,  '2025-06-03', 'add_to_cart'),
(13, 5,  '2025-06-03', 'checkout'),
(14, 5,  '2025-06-03', 'purchase'),
(15, 6,  '2025-06-03', 'visit'),
(16, 6,  '2025-06-04', 'visit'),
(17, 7,  '2025-06-04', 'visit'),
(18, 7,  '2025-06-04', 'add_to_cart'),
(19, 8,  '2025-06-05', 'visit'),
(20, 8,  '2025-06-05', 'add_to_cart'),
(21, 8,  '2025-06-05', 'checkout'),
(22, 8,  '2025-06-05', 'purchase'),
(23, 1,  '2025-06-06', 'visit'),
(24, 9,  '2025-06-06', 'visit'),
(25, 10, '2025-06-07', 'visit'),
(26, 10, '2025-06-07', 'add_to_cart'),
(27, 10, '2025-06-07', 'checkout');

-- ---------------------------------------------------------------------
-- daily_sales : daily revenue of two offline stores
-- ---------------------------------------------------------------------
CREATE TABLE daily_sales (
    sale_date  VARCHAR(10),
    store      VARCHAR(20),
    revenue    INT
);

INSERT INTO daily_sales VALUES
('2025-06-01', 'Andheri', 12000), ('2025-06-01', 'Koramangala', 9000),
('2025-06-02', 'Andheri', 15000), ('2025-06-02', 'Koramangala', 9500),
('2025-06-03', 'Andheri', 11000), ('2025-06-03', 'Koramangala', 14000),
('2025-06-04', 'Andheri', 18000), ('2025-06-04', 'Koramangala', 13000),
('2025-06-05', 'Andheri', 17500), ('2025-06-05', 'Koramangala', 13000),
('2025-06-06', 'Andheri', 21000), ('2025-06-06', 'Koramangala', 20000),
('2025-06-07', 'Andheri', 9000),  ('2025-06-07', 'Koramangala', 22000),
('2025-06-08', 'Andheri', 16000), ('2025-06-08', 'Koramangala', 8000);

-- ---------------------------------------------------------------------
-- user_logins : app logins (user 5 has one accidental duplicate row)
-- ---------------------------------------------------------------------
CREATE TABLE user_logins (
    login_id    INT PRIMARY KEY,
    user_id     INT,
    login_date  VARCHAR(10)
);

INSERT INTO user_logins VALUES
(1,  1, '2025-06-01'), (2,  1, '2025-06-02'), (3,  1, '2025-06-03'),
(4,  1, '2025-06-05'), (5,  1, '2025-06-06'),
(6,  2, '2025-06-01'), (7,  2, '2025-06-03'),
(8,  3, '2025-06-02'), (9,  3, '2025-06-03'), (10, 3, '2025-06-04'), (11, 3, '2025-06-05'),
(12, 4, '2025-06-04'),
(13, 5, '2025-06-01'), (14, 5, '2025-06-01'), (15, 5, '2025-06-02');
