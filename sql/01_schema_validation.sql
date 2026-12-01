-- ============================================================
-- E-COMMERCE BUSINESS INTELLIGENCE
-- SQL SCHEMA VALIDATION
-- ============================================================


-- ============================================================
-- 1. Check duplicate order IDs
-- ============================================================

SELECT
    order_id,
    COUNT(*) AS record_count
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;


-- ============================================================
-- 2. Check orphan order items
-- ============================================================

SELECT COUNT(*) AS orphan_order_items
FROM order_items oi
LEFT JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_id IS NULL;


-- ============================================================
-- 3. Check orphan products
-- ============================================================

SELECT COUNT(*) AS orphan_products
FROM order_items oi
LEFT JOIN products p
    ON oi.product_id = p.product_id
WHERE p.product_id IS NULL;


-- ============================================================
-- 4. Check orphan sellers
-- ============================================================

SELECT COUNT(*) AS orphan_sellers
FROM order_items oi
LEFT JOIN sellers s
    ON oi.seller_id = s.seller_id
WHERE s.seller_id IS NULL;


-- ============================================================
-- 5. Check orphan customers
-- ============================================================

SELECT COUNT(*) AS orphan_customers
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;


-- ============================================================
-- 6. Check orphan payments
-- ============================================================

SELECT COUNT(*) AS orphan_payments
FROM payments p
LEFT JOIN orders o
    ON p.order_id = o.order_id
WHERE o.order_id IS NULL;


-- ============================================================
-- 7. Check orphan reviews
-- ============================================================

SELECT COUNT(*) AS orphan_reviews
FROM reviews r
LEFT JOIN orders o
    ON r.order_id = o.order_id
WHERE o.order_id IS NULL;


-- ============================================================
-- 8. Check duplicate customer IDs
-- ============================================================

SELECT
    customer_id,
    COUNT(*) AS record_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1;


-- ============================================================
-- 9. Check duplicate product IDs
-- ============================================================

SELECT
    product_id,
    COUNT(*) AS record_count
FROM products
GROUP BY product_id
HAVING COUNT(*) > 1;


-- ============================================================
-- 10. Check duplicate seller IDs
-- ============================================================

SELECT
    seller_id,
    COUNT(*) AS record_count
FROM sellers
GROUP BY seller_id
HAVING COUNT(*) > 1;
