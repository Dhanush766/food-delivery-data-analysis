-- MySQL 8.0: Business analysis queries
USE food_delivery;

-- Q1. Overall KPIs (delivered orders only for revenue)
SELECT
    COUNT(*)                                                         AS total_orders,
    SUM(order_status = 'Delivered')                                  AS delivered_orders,
    ROUND(SUM(CASE WHEN order_status = 'Delivered' THEN revenue END), 0) AS total_revenue,
    ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN net_order_value END), 1) AS avg_order_value,
    ROUND(AVG(delivery_time_min), 1)                                 AS avg_delivery_min,
    ROUND(AVG(customer_rating), 2)                                   AS avg_rating,
    ROUND(100 * AVG(order_status = 'Cancelled'), 1)                  AS cancel_rate_pct,
    ROUND(100 * AVG(order_status = 'Refunded'), 1)                   AS refund_rate_pct
FROM orders;

-- Q2. Revenue, orders and AOV by city, with revenue share
SELECT city,
       COUNT(*)                                   AS delivered_orders,
       ROUND(SUM(revenue), 0)                     AS revenue,
       ROUND(AVG(net_order_value), 1)             AS avg_order_value,
       ROUND(100 * SUM(revenue) / SUM(SUM(revenue)) OVER (), 1) AS revenue_share_pct
FROM orders
WHERE order_status = 'Delivered'
GROUP BY city
ORDER BY revenue DESC;

-- Q3. Top cuisines by revenue, ranked within each city (window function)
SELECT city, cuisine, revenue, cuisine_rank
FROM (
    SELECT city, cuisine,
           ROUND(SUM(revenue), 0) AS revenue,
           RANK() OVER (PARTITION BY city ORDER BY SUM(revenue) DESC) AS cuisine_rank
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY city, cuisine
) t
WHERE cuisine_rank <= 3
ORDER BY city, cuisine_rank;

-- Q4. Peak ordering hours
SELECT order_hour, COUNT(*) AS orders
FROM orders
GROUP BY order_hour
ORDER BY orders DESC
LIMIT 5;

-- Q5. Month-over-month revenue growth (LAG)
WITH monthly AS (
    SELECT month, SUM(revenue) AS revenue
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY month
)
SELECT month,
       ROUND(revenue, 0) AS revenue,
       ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- Q6. Effect of rain and distance band on delivery time
SELECT is_raining,
       CASE WHEN distance_km < 3 THEN '0-3 km'
            WHEN distance_km < 6 THEN '3-6 km'
            WHEN distance_km < 9 THEN '6-9 km'
            ELSE '9+ km' END AS distance_band,
       COUNT(*) AS orders,
       ROUND(AVG(delivery_time_min), 1) AS avg_delivery_min
FROM orders
WHERE order_status = 'Delivered'
GROUP BY is_raining, distance_band
ORDER BY distance_band, is_raining;

-- Q7. Does delivery speed affect rating?
SELECT delivery_speed,
       COUNT(*) AS orders,
       ROUND(AVG(customer_rating), 2) AS avg_rating,
       ROUND(100 * AVG(customer_rating <= 2), 1) AS pct_low_ratings
FROM orders
WHERE order_status = 'Delivered' AND delivery_speed IS NOT NULL
GROUP BY delivery_speed
ORDER BY avg_rating DESC;

-- Q8. Cancellation and refund rate by city
SELECT city,
       COUNT(*) AS orders,
       ROUND(100 * AVG(order_status = 'Cancelled'), 1) AS cancel_pct,
       ROUND(100 * AVG(order_status = 'Refunded'), 1)  AS refund_pct
FROM orders
GROUP BY city
ORDER BY cancel_pct DESC;

-- Q9. Payment method mix and average order value
SELECT payment_method,
       COUNT(*) AS orders,
       ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct,
       ROUND(AVG(net_order_value), 1) AS avg_order_value
FROM orders
GROUP BY payment_method
ORDER BY orders DESC;

-- Q10. Customer segmentation: top 20% spenders (NTILE)
WITH cust AS (
    SELECT customer_id, COUNT(*) AS orders, SUM(revenue) AS spend
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY customer_id
),
ranked AS (
    SELECT *, NTILE(5) OVER (ORDER BY spend DESC) AS quintile
    FROM cust
)
SELECT quintile,
       COUNT(*) AS customers,
       ROUND(SUM(spend), 0) AS spend,
       ROUND(100 * SUM(spend) / SUM(SUM(spend)) OVER (), 1) AS spend_share_pct
FROM ranked
GROUP BY quintile
ORDER BY quintile;

-- Q11. Best and worst riders (min 20 deliveries)
SELECT delivery_partner_id,
       COUNT(*) AS deliveries,
       ROUND(AVG(delivery_time_min), 1) AS avg_min,
       ROUND(AVG(customer_rating), 2)   AS avg_rating
FROM orders
WHERE order_status = 'Delivered'
GROUP BY delivery_partner_id
HAVING COUNT(*) >= 20
ORDER BY avg_rating DESC, avg_min ASC
LIMIT 10;

-- Q12. Weekend vs weekday demand
SELECT is_weekend,
       COUNT(*) AS orders,
       ROUND(AVG(net_order_value), 1) AS avg_order_value
FROM orders
GROUP BY is_weekend;
