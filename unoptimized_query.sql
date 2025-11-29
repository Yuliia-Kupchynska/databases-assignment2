-- UNOPTIMIZED QUERY
-- Task: Find total revenue from French and German customers in 2025
EXPLAIN ANALYZE

SELECT 
    c.first_name,
    c.last_name,
    c.country,
    SUM(od.quantity * od.price_per_unit) as total_spent
FROM 
    customers c,
    orders o,
    order_details od
WHERE 
    c.customer_id = o.customer_id
    AND o.order_id = od.order_id
    AND (UPPER(c.country) = 'FRANCE' OR UPPER(c.country) = 'GERMANY')
    AND YEAR(o.order_date) = 2025
GROUP BY 
    c.customer_id
ORDER BY 
    total_spent DESC;