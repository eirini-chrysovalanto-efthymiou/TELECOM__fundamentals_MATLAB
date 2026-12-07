-- name: paid_sales_overview
WITH paid_order_totals AS (
    SELECT o.order_id, o.customer_id,
           COALESCE(SUM(i.quantity * i.unit_price_cents), 0) AS total_cents,
           COALESCE(SUM(i.quantity), 0) AS units
    FROM orders AS o LEFT JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.order_id, o.customer_id
)
SELECT COUNT(*) AS paid_orders, COUNT(DISTINCT customer_id) AS paying_customers,
       COALESCE(SUM(units), 0) AS units, COALESCE(SUM(total_cents), 0) AS revenue_cents,
       ROUND(AVG(total_cents), 2) AS average_order_cents
FROM paid_order_totals;

-- name: monthly_paid_revenue
SELECT strftime('%Y-%m', o.order_date) AS month,
       COUNT(DISTINCT o.order_id) AS paid_orders,
       COALESCE(SUM(i.quantity * i.unit_price_cents), 0) AS revenue_cents
FROM orders AS o LEFT JOIN order_items AS i ON i.order_id = o.order_id
WHERE o.status = 'paid'
GROUP BY strftime('%Y-%m', o.order_date)
ORDER BY month;

-- name: all_customers_revenue
WITH totals AS (
    SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS paid_orders,
           SUM(i.quantity * i.unit_price_cents) AS revenue_cents
    FROM orders AS o LEFT JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.customer_id
)
SELECT c.customer_id, c.customer_name, COALESCE(t.paid_orders, 0) AS paid_orders,
       COALESCE(t.revenue_cents, 0) AS revenue_cents
FROM customers AS c LEFT JOIN totals AS t ON t.customer_id = c.customer_id
ORDER BY revenue_cents DESC, c.customer_id;

-- name: product_revenue_including_unsold
WITH sold AS (
    SELECT i.product_id, SUM(i.quantity) AS units,
           SUM(i.quantity * i.unit_price_cents) AS revenue_cents
    FROM order_items AS i JOIN orders AS o ON o.order_id = i.order_id
    WHERE o.status = 'paid'
    GROUP BY i.product_id
)
SELECT p.product_name, p.category, COALESCE(s.units, 0) AS units,
       COALESCE(s.revenue_cents, 0) AS revenue_cents
FROM products AS p LEFT JOIN sold AS s ON s.product_id = p.product_id
ORDER BY revenue_cents DESC, p.product_id;
