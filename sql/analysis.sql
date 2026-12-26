-- View all customers
SELECT * FROM customers;

-- Total records
SELECT COUNT(*) FROM customers;

-- Total sales amount
SELECT SUM(amount) AS total_amount
FROM customers;

-- Sales by city
SELECT
    city,
    SUM(amount) AS total_sales
FROM customers
GROUP BY city
ORDER BY total_sales DESC;

-- Orders by status
SELECT
    status,
    COUNT(*) AS total_orders
FROM customers
GROUP BY status;

-- Average order amount
SELECT AVG(amount) AS average_amount
FROM customers;

-- Top customers by spending
SELECT
    name,
    SUM(amount) AS total_spending
FROM customers
GROUP BY customer_id, name
ORDER BY total_spending DESC;