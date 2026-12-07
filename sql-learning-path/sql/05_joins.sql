-- name: paid_order_details
SELECT o.order_id, c.customer_name, p.product_name, i.quantity,
       i.quantity * i.unit_price_cents AS line_revenue_cents
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
JOIN order_items AS i ON i.order_id = o.order_id
JOIN products AS p ON p.product_id = i.product_id
WHERE o.status = 'paid'
ORDER BY o.order_id, p.product_id;

-- name: customers_including_zero_orders
SELECT c.customer_id, c.customer_name, COUNT(o.order_id) AS paid_orders
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'paid'
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;

-- name: products_never_ordered
SELECT p.product_id, p.product_name
FROM products AS p
LEFT JOIN order_items AS i ON i.product_id = p.product_id
WHERE i.order_id IS NULL
ORDER BY p.product_id;
