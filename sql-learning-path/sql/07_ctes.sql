-- name: customer_revenue_cte
WITH paid_totals AS (
    SELECT o.customer_id, SUM(i.quantity * i.unit_price_cents) AS revenue_cents
    FROM orders AS o
    JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.customer_id
)
SELECT c.customer_id, c.customer_name, COALESCE(t.revenue_cents, 0) AS revenue_cents
FROM customers AS c
LEFT JOIN paid_totals AS t ON t.customer_id = c.customer_id
ORDER BY revenue_cents DESC, c.customer_id;

-- name: same_revenue_with_derived_table
SELECT c.customer_id, c.customer_name, COALESCE(t.revenue_cents, 0) AS revenue_cents
FROM customers AS c
LEFT JOIN (
    SELECT o.customer_id, SUM(i.quantity * i.unit_price_cents) AS revenue_cents
    FROM orders AS o
    JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.customer_id
) AS t ON t.customer_id = c.customer_id
ORDER BY revenue_cents DESC, c.customer_id;

-- name: large_paid_orders
WITH order_totals AS (
    SELECT o.order_id, SUM(i.quantity * i.unit_price_cents) AS total_cents
    FROM orders AS o JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.order_id
)
SELECT order_id, total_cents FROM order_totals
WHERE total_cents > (SELECT AVG(total_cents) FROM order_totals)
ORDER BY total_cents DESC, order_id;
