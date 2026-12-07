-- name: orders_by_status
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;

-- name: paid_order_statistics
SELECT COUNT(DISTINCT o.order_id) AS paid_orders,
       COUNT(*) AS item_lines, SUM(i.quantity) AS units,
       SUM(i.quantity * i.unit_price_cents) AS revenue_cents
FROM orders AS o
JOIN order_items AS i ON i.order_id = o.order_id
WHERE o.status = 'paid';

-- name: repeat_customers
SELECT customer_id, COUNT(*) AS paid_orders
FROM orders
WHERE status = 'paid'
GROUP BY customer_id
HAVING COUNT(*) >= 2
ORDER BY customer_id;

-- name: null_count_difference
SELECT COUNT(*) AS customer_rows, COUNT(city) AS known_cities
FROM customers;
