-- name: affordable_stationery
SELECT product_name, list_price_cents
FROM products
WHERE category = 'Stationery' AND list_price_cents BETWEEN 100 AND 400
ORDER BY list_price_cents, product_id;

-- name: selected_cities
SELECT customer_name, city
FROM customers
WHERE city IN ('Athens', 'Ioannina') OR city IS NULL
ORDER BY customer_id;

-- name: names_starting_with_n
SELECT product_name
FROM products
WHERE product_name LIKE 'N%'
ORDER BY product_id;

-- name: february_paid_orders
SELECT order_id, order_date
FROM orders
WHERE status = 'paid' AND order_date >= '2026-02-01' AND order_date < '2026-03-01'
ORDER BY order_date, order_id;
