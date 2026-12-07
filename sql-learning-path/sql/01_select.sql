-- name: product_catalogue
SELECT product_id, product_name, category,
       list_price_cents / 100.0 AS price_eur
FROM products
ORDER BY product_id;

-- name: distinct_categories
SELECT DISTINCT category
FROM products
ORDER BY category;

-- name: latest_paid_orders
SELECT order_id, order_date, customer_id
FROM orders
WHERE status = 'paid'
ORDER BY order_date DESC, order_id DESC
LIMIT 3;
