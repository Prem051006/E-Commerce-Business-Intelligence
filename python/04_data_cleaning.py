import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Set project paths
# --------------------------------------------------

RAW_DATA_PATH = ROOT / "data/raw"
CLEANED_DATA_PATH = ROOT / "data/cleaned"

# Create cleaned folder if it doesn't exist
CLEANED_DATA_PATH.mkdir(parents=True, exist_ok=True)


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("DATA CLEANING & STANDARDIZATION")
print("=" * 70)


# --------------------------------------------------
# 2. Load raw datasets
# --------------------------------------------------

customers = pd.read_csv(
    RAW_DATA_PATH / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    RAW_DATA_PATH / "olist_orders_dataset.csv"
)

order_items = pd.read_csv(
    RAW_DATA_PATH / "olist_order_items_dataset.csv"
)

payments = pd.read_csv(
    RAW_DATA_PATH / "olist_order_payments_dataset.csv"
)

reviews = pd.read_csv(
    RAW_DATA_PATH / "olist_order_reviews_dataset.csv"
)

products = pd.read_csv(
    RAW_DATA_PATH / "olist_products_dataset.csv"
)

sellers = pd.read_csv(
    RAW_DATA_PATH / "olist_sellers_dataset.csv"
)

geolocation = pd.read_csv(
    RAW_DATA_PATH / "olist_geolocation_dataset.csv"
)

category_translation = pd.read_csv(
    RAW_DATA_PATH / "product_category_name_translation.csv"
)


# --------------------------------------------------
# 3. Clean column names
# --------------------------------------------------

def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


datasets = {
    "customers": customers,
    "orders": orders,
    "order_items": order_items,
    "payments": payments,
    "reviews": reviews,
    "products": products,
    "sellers": sellers,
    "geolocation": geolocation,
    "category_translation": category_translation
}


for name, df in datasets.items():
    datasets[name] = clean_column_names(df)


# Reassign cleaned dataframes
customers = datasets["customers"]
orders = datasets["orders"]
order_items = datasets["order_items"]
payments = datasets["payments"]
reviews = datasets["reviews"]
products = datasets["products"]
sellers = datasets["sellers"]
geolocation = datasets["geolocation"]
category_translation = datasets["category_translation"]


# --------------------------------------------------
# 4. Standardize text columns
# --------------------------------------------------

text_columns = {
    "customers": ["customer_city", "customer_state"],
    "orders": ["order_status"],
    "payments": ["payment_type"],
    "products": ["product_category_name"],
    "sellers": ["seller_city", "seller_state"],
    "geolocation": ["geolocation_city", "geolocation_state"]
}


for dataset_name, columns in text_columns.items():

    df = datasets[dataset_name]

    for column in columns:

        if column in df.columns:

            df[column] = (
                df[column]
                .astype("string")
                .str.strip()
                .str.lower()
            )


# --------------------------------------------------
# 5. Convert date columns
# --------------------------------------------------

order_date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in order_date_columns:

    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )


order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)


reviews["review_creation_date"] = pd.to_datetime(
    reviews["review_creation_date"],
    errors="coerce"
)

reviews["review_answer_timestamp"] = pd.to_datetime(
    reviews["review_answer_timestamp"],
    errors="coerce"
)


# --------------------------------------------------
# 6. Standardize missing text values
# --------------------------------------------------

products["product_category_name"] = (
    products["product_category_name"]
    .fillna("unknown")
)


reviews["review_comment_title"] = (
    reviews["review_comment_title"]
    .fillna("")
)

reviews["review_comment_message"] = (
    reviews["review_comment_message"]
    .fillna("")
)


# --------------------------------------------------
# 7. Remove duplicate geolocation records
# --------------------------------------------------

geolocation_before = len(geolocation)

geolocation = geolocation.drop_duplicates()

geolocation_after = len(geolocation)

print("\nGEOLOCATION CLEANING")
print("-" * 70)

print(f"Rows before: {geolocation_before:,}")
print(f"Rows after:  {geolocation_after:,}")
print(
    f"Duplicates removed: "
    f"{geolocation_before - geolocation_after:,}"
)


# --------------------------------------------------
# 8. Add derived sales fields
# --------------------------------------------------

order_items["quantity"] = 1

order_items["gross_item_value"] = (
    order_items["price"]
    + order_items["freight_value"]
)


# --------------------------------------------------
# 9. Add date attributes to orders
# --------------------------------------------------

orders["order_date"] = (
    orders["order_purchase_timestamp"]
    .dt.date
)

orders["order_year"] = (
    orders["order_purchase_timestamp"]
    .dt.year
)

orders["order_month"] = (
    orders["order_purchase_timestamp"]
    .dt.month
)


# --------------------------------------------------
# 10. Save cleaned datasets
# --------------------------------------------------

cleaned_datasets = {
    "customers": customers,
    "orders": orders,
    "order_items": order_items,
    "payments": payments,
    "reviews": reviews,
    "products": products,
    "sellers": sellers,
    "geolocation": geolocation,
    "category_translation": category_translation
}


for name, df in cleaned_datasets.items():

    output_file = (
        CLEANED_DATA_PATH /
        f"{name}.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    print(
        f"Saved: {output_file}"
    )


# --------------------------------------------------
# 11. Final validation
# --------------------------------------------------

print("\nVALIDATION")
print("-" * 70)

for name, df in cleaned_datasets.items():

    print(
        f"{name:<25} "
        f"{len(df):>10,} rows | "
        f"{len(df.columns):>3} columns"
    )


print("\n" + "=" * 70)
print("DATA CLEANING COMPLETE")
print("=" * 70)
