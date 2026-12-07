-- name: text_and_nulls
SELECT customer_id, UPPER(customer_name) AS name_upper,
       COALESCE(city, 'Unknown') AS city_label,
       LENGTH(customer_name) AS name_length
FROM customers
ORDER BY customer_id;

-- name: price_labels
SELECT product_name, ROUND(list_price_cents / 100.0, 2) AS price_eur,
       CASE WHEN list_price_cents < 500 THEN 'under 5 EUR'
            ELSE '5 EUR or more' END AS price_band
FROM products
ORDER BY product_id;

-- name: order_months
SELECT order_id, strftime('%Y-%m', order_date) AS order_month,
       SUBSTR(status, 1, 1) AS status_initial
FROM orders
ORDER BY order_id;
