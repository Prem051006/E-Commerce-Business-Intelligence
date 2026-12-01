import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Set the raw data folder
# --------------------------------------------------

RAW_DATA_PATH = ROOT / "data/raw"


# --------------------------------------------------
# 2. Load the main datasets
# --------------------------------------------------

customers = pd.read_csv(RAW_DATA_PATH / "olist_customers_dataset.csv")
orders = pd.read_csv(RAW_DATA_PATH / "olist_orders_dataset.csv")
order_items = pd.read_csv(RAW_DATA_PATH / "olist_order_items_dataset.csv")
payments = pd.read_csv(RAW_DATA_PATH / "olist_order_payments_dataset.csv")
products = pd.read_csv(RAW_DATA_PATH / "olist_products_dataset.csv")
sellers = pd.read_csv(RAW_DATA_PATH / "olist_sellers_dataset.csv")


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("RELATIONSHIP & BUSINESS STRUCTURE ANALYSIS")
print("=" * 70)


# --------------------------------------------------
# 3. Unique entity counts
# --------------------------------------------------

print("\nENTITY COUNTS")
print("-" * 70)

print(f"Customers: {customers['customer_unique_id'].nunique():,}")
print(f"Customer records: {customers['customer_id'].nunique():,}")
print(f"Orders: {orders['order_id'].nunique():,}")
print(f"Products: {products['product_id'].nunique():,}")
print(f"Sellers: {sellers['seller_id'].nunique():,}")


# --------------------------------------------------
# 4. Order status analysis
# --------------------------------------------------

print("\nORDER STATUS")
print("-" * 70)

print(orders["order_status"].value_counts())


# --------------------------------------------------
# 5. Orders per customer
# --------------------------------------------------

orders_per_customer = (
    orders.groupby("customer_id")["order_id"]
    .nunique()
)

print("\nORDERS PER CUSTOMER")
print("-" * 70)

print(f"Average orders per customer record: {orders_per_customer.mean():.2f}")
print(f"Maximum orders for one customer record: {orders_per_customer.max()}")


# --------------------------------------------------
# 6. Items per order
# --------------------------------------------------

items_per_order = (
    order_items.groupby("order_id")["order_item_id"]
    .count()
)

print("\nITEMS PER ORDER")
print("-" * 70)

print(f"Average items per order: {items_per_order.mean():.2f}")
print(f"Maximum items in one order: {items_per_order.max()}")


# --------------------------------------------------
# 7. Payments per order
# --------------------------------------------------

payments_per_order = (
    payments.groupby("order_id")["payment_sequential"]
    .count()
)

print("\nPAYMENTS PER ORDER")
print("-" * 70)

print(f"Average payment records per order: {payments_per_order.mean():.2f}")
print(f"Maximum payment records for one order: {payments_per_order.max()}")


# --------------------------------------------------
# 8. Product sales coverage
# --------------------------------------------------

products_sold = order_items["product_id"].nunique()

print("\nPRODUCT COVERAGE")
print("-" * 70)

print(f"Products in product master: {products['product_id'].nunique():,}")
print(f"Products appearing in orders: {products_sold:,}")

unsold_products = (
    products["product_id"].nunique() - products_sold
)

print(f"Products with no recorded order item: {unsold_products:,}")


# --------------------------------------------------
# 9. Seller activity
# --------------------------------------------------

seller_orders = (
    order_items.groupby("seller_id")["order_id"]
    .nunique()
)

print("\nSELLER ACTIVITY")
print("-" * 70)

print(f"Average orders per seller: {seller_orders.mean():.2f}")
print(f"Maximum orders handled by one seller: {seller_orders.max()}")


# --------------------------------------------------
# 10. Date range
# --------------------------------------------------

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

print("\nORDER DATE RANGE")
print("-" * 70)

print(f"First order: {orders['order_purchase_timestamp'].min()}")
print(f"Latest order: {orders['order_purchase_timestamp'].max()}")


# --------------------------------------------------
# 11. Customer geographic distribution
# --------------------------------------------------

print("\nCUSTOMER GEOGRAPHIC DISTRIBUTION")
print("-" * 70)

print("Top 10 customer states:")

print(
    customers["customer_state"]
    .value_counts()
    .head(10)
)


# --------------------------------------------------
# 12. Basic revenue metrics
# --------------------------------------------------

total_product_sales = order_items["price"].sum()
total_freight = order_items["freight_value"].sum()

print("\nBASIC SALES METRICS")
print("-" * 70)

print(f"Product sales: R$ {total_product_sales:,.2f}")
print(f"Freight value: R$ {total_freight:,.2f}")
print(
    f"Product sales + freight: "
    f"R$ {total_product_sales + total_freight:,.2f}"
)


# --------------------------------------------------
# 13. Completion
# --------------------------------------------------

print("\n" + "=" * 70)
print("RELATIONSHIP ANALYSIS COMPLETE")
print("=" * 70)
