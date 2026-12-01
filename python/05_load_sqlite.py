import pandas as pd
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

CLEANED_DATA_PATH = ROOT / "data/cleaned"
DATABASE_PATH = ROOT / "sql/ecommerce.db"

# Make sure the SQL folder exists
DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("SQLITE DATABASE CREATION")
print("=" * 70)


# --------------------------------------------------
# 2. Connect to SQLite database
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

print(f"\nDatabase created/connected:")
print(DATABASE_PATH)


# --------------------------------------------------
# 3. Define tables to load
# --------------------------------------------------

tables = {
    "customers": "customers.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv",
    "reviews": "reviews.csv",
    "products": "products.csv",
    "sellers": "sellers.csv",
    "geolocation": "geolocation.csv",
    "category_translation": "category_translation.csv"
}


# --------------------------------------------------
# 4. Load cleaned CSVs into SQLite
# --------------------------------------------------

print("\nLOADING TABLES")
print("-" * 70)

for table_name, file_name in tables.items():

    file_path = CLEANED_DATA_PATH / file_name

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(
        f"{table_name:<25}"
        f"{len(df):>10,} rows"
    )


# --------------------------------------------------
# 5. Verify database tables
# --------------------------------------------------

print("\nDATABASE TABLES")
print("-" * 70)

cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name;
""")

database_tables = cursor.fetchall()

for table in database_tables:
    print(f"- {table[0]}")


# --------------------------------------------------
# 6. Verify row counts
# --------------------------------------------------

print("\nROW COUNT VALIDATION")
print("-" * 70)

for table in database_tables:

    table_name = table[0]

    cursor.execute(
        f'SELECT COUNT(*) FROM "{table_name}"'
    )

    count = cursor.fetchone()[0]

    print(
        f"{table_name:<25}"
        f"{count:>10,} rows"
    )


# --------------------------------------------------
# 7. Close connection
# --------------------------------------------------

connection.close()


print("\n" + "=" * 70)
print("SQLITE DATABASE CREATION COMPLETE")
print("=" * 70)
