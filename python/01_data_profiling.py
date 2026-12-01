import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Set the raw data folder
# --------------------------------------------------

RAW_DATA_PATH = ROOT / "data/raw"


# --------------------------------------------------
# 2. Find all CSV files
# --------------------------------------------------

csv_files = list(RAW_DATA_PATH.glob("*.csv"))

print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("DATA PROFILING REPORT")
print("=" * 70)

print(f"\nTotal CSV files found: {len(csv_files)}")


# --------------------------------------------------
# 3. Profile each CSV file
# --------------------------------------------------

for file in csv_files:

    print("\n" + "=" * 70)
    print(f"FILE: {file.name}")
    print("=" * 70)

    # Read CSV
    df = pd.read_csv(file)

    # Basic information
    print(f"\nRows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    # Column names
    print("\nColumns:")
    for column in df.columns:
        print(f"  - {column}")

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if len(missing) == 0:
        print("  No missing values")
    else:
        print(missing)

    # Duplicate rows
    duplicates = df.duplicated().sum()

    print(f"\nDuplicate Rows: {duplicates:,}")

    # Preview
    print("\nFirst 3 Rows:")
    print(df.head(3))


print("\n" + "=" * 70)
print("DATA PROFILING COMPLETE")
print("=" * 70)
