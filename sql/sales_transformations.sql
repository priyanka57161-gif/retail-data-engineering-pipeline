CREATE TABLE IF NOT EXISTS RETAIL_SALES (
    order_id INT,
    customer_id VARCHAR(20),
    product VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(10,2),
    order_date DATE,
    total_sales DECIMAL(12,2)
);

-- Product-wise sales analysis
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_sales) AS total_revenue
FROM RETAIL_SALES
GROUP BY product;

-- Daily sales analysis
SELECT
    order_date,
    SUM(total_sales) AS daily_revenue
FROM RETAIL_SALES
GROUP BY order_date
ORDER BY order_date;
