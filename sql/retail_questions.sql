-- Retail Customer Pulse: SQLite-compatible analysis queries

-- 1. Revenue and repeat rate by customer segment
WITH customer_order_summary AS (
    SELECT customer_id, segment,
           COUNT(DISTINCT order_id) AS customer_order_count,
           SUM(net_value) AS customer_revenue
    FROM retail_orders
    GROUP BY customer_id, segment
)
SELECT segment,
       COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(customer_revenue), 2) AS revenue,
       ROUND(AVG(customer_revenue / customer_order_count), 2) AS average_order_value,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN customer_order_count > 1 THEN customer_id END)
             / COUNT(DISTINCT customer_id), 1) AS repeat_rate_pct
FROM customer_order_summary
GROUP BY segment
ORDER BY revenue DESC;

-- 2. Category economics, including discount intensity
SELECT category,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_value), 2) AS revenue,
       ROUND(AVG(discount_rate) * 100, 1) AS average_discount_pct,
       ROUND(SUM(net_value) / COUNT(DISTINCT customer_id), 2) AS revenue_per_customer
FROM retail_orders
GROUP BY category
ORDER BY revenue_per_customer DESC;

-- 3. Monthly channel trend
SELECT strftime('%Y-%m', order_date) AS month,
       channel,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_value), 2) AS revenue
FROM retail_orders
GROUP BY month, channel
ORDER BY month, revenue DESC;

-- 4. Win-back audience: one-time customers with meaningful spend
SELECT customer_id, segment, region,
       ROUND(SUM(net_value), 2) AS lifetime_revenue,
       MAX(order_date) AS last_order_date
FROM retail_orders
GROUP BY customer_id, segment, region
HAVING COUNT(DISTINCT order_id) = 1 AND SUM(net_value) >= 75
ORDER BY lifetime_revenue DESC;
