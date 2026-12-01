import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

DATABASE_PATH = ROOT / "sql/ecommerce.db"
SQL_FILE_PATH = ROOT / "sql/01_schema_validation.sql"


# --------------------------------------------------
# 2. Connect to database
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("SQL SCHEMA VALIDATION")
print("=" * 70)


# --------------------------------------------------
# 3. Validation queries
# --------------------------------------------------

queries = {

    "Duplicate Order IDs": """
        SELECT COUNT(*)
        FROM (
            SELECT order_id
            FROM orders
            GROUP BY order_id
            HAVING COUNT(*) > 1
        );
    """,

    "Orphan Order Items": """
        SELECT COUNT(*)
        FROM order_items oi
        LEFT JOIN orders o
            ON oi.order_id = o.order_id
        WHERE o.order_id IS NULL;
    """,

    "Orphan Products": """
        SELECT COUNT(*)
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        WHERE p.product_id IS NULL;
    """,

    "Orphan Sellers": """
        SELECT COUNT(*)
        FROM order_items oi
        LEFT JOIN sellers s
            ON oi.seller_id = s.seller_id
        WHERE s.seller_id IS NULL;
    """,

    "Orphan Customers": """
        SELECT COUNT(*)
        FROM orders o
        LEFT JOIN customers c
            ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL;
    """,

    "Orphan Payments": """
        SELECT COUNT(*)
        FROM payments p
        LEFT JOIN orders o
            ON p.order_id = o.order_id
        WHERE o.order_id IS NULL;
    """,

    "Orphan Reviews": """
        SELECT COUNT(*)
        FROM reviews r
        LEFT JOIN orders o
            ON r.order_id = o.order_id
        WHERE o.order_id IS NULL;
    """,

    "Duplicate Customer IDs": """
        SELECT COUNT(*)
        FROM (
            SELECT customer_id
            FROM customers
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        );
    """,

    "Duplicate Product IDs": """
        SELECT COUNT(*)
        FROM (
            SELECT product_id
            FROM products
            GROUP BY product_id
            HAVING COUNT(*) > 1
        );
    """,

    "Duplicate Seller IDs": """
        SELECT COUNT(*)
        FROM (
            SELECT seller_id
            FROM sellers
            GROUP BY seller_id
            HAVING COUNT(*) > 1
        );
    """
}


# --------------------------------------------------
# 4. Run validation
# --------------------------------------------------

print("\nVALIDATION RESULTS")
print("-" * 70)

for test_name, query in queries.items():

    cursor.execute(query)

    result = cursor.fetchone()[0]

    status = "PASS" if result == 0 else "CHECK"

    print(
        f"{test_name:<30} "
        f"{result:>8} | {status}"
    )


# --------------------------------------------------
# 5. Database table check
# --------------------------------------------------

print("\nDATABASE TABLES")
print("-" * 70)

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name;
""")

tables = cursor.fetchall()

for table in tables:
    print(f"✓ {table[0]}")


# --------------------------------------------------
# 6. Close database
# --------------------------------------------------

connection.close()


print("\n" + "=" * 70)
print("SQL SCHEMA VALIDATION COMPLETE")
print("=" * 70)
