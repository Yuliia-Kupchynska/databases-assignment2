CREATE INDEX idx_customer_country ON customers(country);
CREATE INDEX idx_orders_date_cust ON orders(order_date, customer_id);

EXPLAIN ANALYZE
WITH TargetCustomers AS (
    SELECT 
        customer_id, 
        first_name, 
        last_name, 
        country
    FROM 
        customers USE INDEX (idx_customer_country) -- force usage of country index
    WHERE 
        country IN ('France', 'Germany')
)
SELECT 
    /*+ JOIN_ORDER(tc, o, od) */ -- force to read customers first
    tc.first_name,
    tc.last_name,
    tc.country,
    SUM(od.quantity * od.price_per_unit) as total_spent
FROM 
    TargetCustomers tc
JOIN 
    orders o USE INDEX (idx_orders_date_cust) -- force usage of date index
    ON tc.customer_id = o.customer_id
JOIN 
    order_details od 
    ON o.order_id = od.order_id
WHERE 
    o.order_date >= '2025-01-01 00:00:00' 
    AND o.order_date < '2026-01-01 00:00:00'
GROUP BY 
    tc.customer_id
ORDER BY 
    total_spent DESC;