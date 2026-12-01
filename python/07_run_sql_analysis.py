import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

DATABASE_PATH = ROOT / "sql/ecommerce.db"
SQL_FILE_PATH = ROOT / "sql/02_sales_analysis.sql"


# --------------------------------------------------
# 2. Connect to SQLite
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("BUSINESS SALES ANALYSIS")
print("=" * 70)


# --------------------------------------------------
# 3. Read SQL file
# --------------------------------------------------

sql_script = SQL_FILE_PATH.read_text(
    encoding="utf-8"
)


# --------------------------------------------------
# 4. Split SQL statements
# --------------------------------------------------

queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]


# --------------------------------------------------
# 5. Execute each query
# --------------------------------------------------

for number, query in enumerate(queries, start=1):

    print("\n" + "=" * 70)
    print(f"QUERY {number}")
    print("=" * 70)

    cursor.execute(query)

    rows = cursor.fetchall()

    column_names = [
        description[0]
        for description in cursor.description
    ]

    print("\n" + " | ".join(column_names))
    print("-" * 70)

    for row in rows:
        print(row)


# --------------------------------------------------
# 6. Close database
# --------------------------------------------------

connection.close()


print("\n" + "=" * 70)
print("SQL BUSINESS ANALYSIS COMPLETE")
print("=" * 70)
