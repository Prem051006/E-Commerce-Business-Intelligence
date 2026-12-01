-- E-Commerce business questions and reusable SQL analyses.
-- Sales amounts are in Brazilian reais (R$).

-- 1. Sales and order KPIs. Product sales exclude freight.
SELECT
    ROUND(SUM(oi.price), 2) AS product_sales,
    ROUND(SUM(oi.freight_value), 2) AS freight_value,
    COUNT(DISTINCT oi.order_id) AS orders,
    ROUND(SUM(oi.price) / NULLIF(COUNT(DISTINCT oi.order_id), 0), 2) AS average_order_value
FROM order_items AS oi;

-- 2. Order status mix.
SELECT
    order_status,
    COUNT(*) AS orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 2) AS order_share_pct
FROM orders
GROUP BY order_status
ORDER BY orders DESC;

-- 3. Monthly product sales and order volume.
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS order_month,
    ROUND(SUM(oi.price), 2) AS product_sales,
    COUNT(DISTINCT o.order_id) AS orders
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_purchase_timestamp IS NOT NULL
GROUP BY order_month
ORDER BY order_month;

-- 4. Top product categories by item sales.
SELECT
    COALESCE(NULLIF(ct.product_category_name_english, ''), p.product_category_name, 'Unknown') AS category,
    ROUND(SUM(oi.price), 2) AS product_sales,
    COUNT(*) AS items_sold
FROM order_items AS oi
LEFT JOIN products AS p ON p.product_id = oi.product_id
LEFT JOIN category_translation AS ct ON ct.product_category_name = p.product_category_name
GROUP BY category
ORDER BY product_sales DESC
LIMIT 15;

-- 5. Payment mix by recorded payment value.
SELECT
    payment_type,
    ROUND(SUM(payment_value), 2) AS payment_value,
    COUNT(DISTINCT order_id) AS orders
FROM payments
GROUP BY payment_type
ORDER BY payment_value DESC;

-- 6. On-time delivery for delivered orders with both timestamps available.
SELECT
    CASE WHEN order_delivered_customer_date <= order_estimated_delivery_date THEN 'On time' ELSE 'Late' END AS delivery_result,
    COUNT(*) AS delivered_orders,
    ROUND(AVG((julianday(order_delivered_customer_date) - julianday(order_purchase_timestamp))), 1) AS avg_days_from_purchase
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL
GROUP BY delivery_result;

-- 7. Review score distribution.
SELECT
    review_score,
    COUNT(*) AS review_records,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM reviews), 2) AS review_share_pct
FROM reviews
GROUP BY review_score
ORDER BY review_score;

-- 8. Customer repeat purchase rate across the full dataset.
WITH customer_order_counts AS (
    SELECT c.customer_unique_id, COUNT(DISTINCT o.order_id) AS orders
    FROM customers AS c
    JOIN orders AS o ON o.customer_id = c.customer_id
    GROUP BY c.customer_unique_id
)
SELECT
    COUNT(*) AS unique_customers,
    SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    ROUND(100.0 * SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS repeat_customer_pct
FROM customer_order_counts;

