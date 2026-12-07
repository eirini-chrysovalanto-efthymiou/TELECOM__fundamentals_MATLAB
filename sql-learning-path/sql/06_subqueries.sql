-- name: above_average_list_price
SELECT product_name, list_price_cents
FROM products
WHERE list_price_cents > (SELECT AVG(list_price_cents) FROM products)
ORDER BY list_price_cents, product_id;

-- name: customers_with_paid_orders
SELECT c.customer_id, c.customer_name
FROM customers AS c
WHERE EXISTS (
    SELECT 1 FROM orders AS o
    WHERE o.customer_id = c.customer_id AND o.status = 'paid'
)
ORDER BY c.customer_id;

-- name: customers_without_orders
SELECT c.customer_id, c.customer_name
FROM customers AS c
WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id)
ORDER BY c.customer_id;

-- name: correlated_order_count
SELECT c.customer_id, c.customer_name,
       (SELECT COUNT(*) FROM orders AS o
        WHERE o.customer_id = c.customer_id AND o.status = 'paid') AS paid_orders
FROM customers AS c
ORDER BY c.customer_id;
