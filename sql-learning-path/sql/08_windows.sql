-- name: order_ranks_with_ties
WITH order_totals AS (
    SELECT o.order_id, SUM(i.quantity * i.unit_price_cents) AS total_cents
    FROM orders AS o JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.order_id
)
SELECT order_id, total_cents,
       ROW_NUMBER() OVER (ORDER BY total_cents DESC, order_id) AS row_num,
       RANK() OVER (ORDER BY total_cents DESC) AS rank_with_gaps,
       DENSE_RANK() OVER (ORDER BY total_cents DESC) AS rank_without_gaps
FROM order_totals
ORDER BY total_cents DESC, order_id;

-- name: customer_running_totals
WITH order_totals AS (
    SELECT o.order_id, o.customer_id, o.order_date,
           SUM(i.quantity * i.unit_price_cents) AS total_cents
    FROM orders AS o JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY o.order_id, o.customer_id, o.order_date
)
SELECT customer_id, order_id, order_date, total_cents,
       SUM(total_cents) OVER (
           PARTITION BY customer_id ORDER BY order_date, order_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_cents
FROM order_totals
ORDER BY customer_id, order_date, order_id;

-- name: month_over_month_change
WITH monthly AS (
    SELECT strftime('%Y-%m', o.order_date) AS month,
           SUM(i.quantity * i.unit_price_cents) AS revenue_cents
    FROM orders AS o JOIN order_items AS i ON i.order_id = o.order_id
    WHERE o.status = 'paid'
    GROUP BY strftime('%Y-%m', o.order_date)
)
SELECT month, revenue_cents,
       LAG(revenue_cents) OVER (ORDER BY month) AS previous_month_cents,
       revenue_cents - LAG(revenue_cents) OVER (ORDER BY month) AS change_cents
FROM monthly
ORDER BY month;
