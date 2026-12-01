import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# --------------------------------------------------
# 1. Set the raw data folder
# --------------------------------------------------

RAW_DATA_PATH = ROOT / "data/raw"


# --------------------------------------------------
# 2. Load required datasets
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


print("=" * 70)
print("E-COMMERCE BUSINESS INTELLIGENCE")
print("CUSTOMER INTELLIGENCE ANALYSIS")
print("=" * 70)


# --------------------------------------------------
# 3. Connect orders with real customers
# --------------------------------------------------

customer_orders = orders.merge(
    customers[
        [
            "customer_id",
            "customer_unique_id",
            "customer_city",
            "customer_state"
        ]
    ],
    on="customer_id",
    how="left"
)


# --------------------------------------------------
# 4. Orders per real customer
# --------------------------------------------------

orders_per_customer = (
    customer_orders
    .groupby("customer_unique_id")["order_id"]
    .nunique()
)


print("\nPURCHASE FREQUENCY")
print("-" * 70)

print(
    f"Unique customers: "
    f"{orders_per_customer.shape[0]:,}"
)

print(
    f"Average orders per customer: "
    f"{orders_per_customer.mean():.2f}"
)

print(
    f"Maximum orders by one customer: "
    f"{orders_per_customer.max()}"
)


# --------------------------------------------------
# 5. One-time vs returning customers
# --------------------------------------------------

one_time_customers = (
    (orders_per_customer == 1).sum()
)

returning_customers = (
    (orders_per_customer > 1).sum()
)

total_customers = len(orders_per_customer)


one_time_percentage = (
    one_time_customers / total_customers * 100
)

returning_percentage = (
    returning_customers / total_customers * 100
)


print("\nCUSTOMER TYPE")
print("-" * 70)

print(
    f"One-time customers: "
    f"{one_time_customers:,} "
    f"({one_time_percentage:.2f}%)"
)

print(
    f"Returning customers: "
    f"{returning_customers:,} "
    f"({returning_percentage:.2f}%)"
)


# --------------------------------------------------
# 6. Purchase frequency distribution
# --------------------------------------------------

print("\nPURCHASE FREQUENCY DISTRIBUTION")
print("-" * 70)

print(
    orders_per_customer
    .value_counts()
    .sort_index()
    .head(10)
)


# --------------------------------------------------
# 7. Customer order summary
# --------------------------------------------------

customer_summary = (
    customer_orders
    .groupby("customer_unique_id")
    .agg(
        orders=("order_id", "nunique"),
        first_purchase=("order_purchase_timestamp", "min"),
        last_purchase=("order_purchase_timestamp", "max")
    )
)


# --------------------------------------------------
# 8. Purchase date analysis
# --------------------------------------------------

customer_summary["first_purchase"] = pd.to_datetime(
    customer_summary["first_purchase"]
)

customer_summary["last_purchase"] = pd.to_datetime(
    customer_summary["last_purchase"]
)

customer_summary["customer_lifetime_days"] = (
    customer_summary["last_purchase"]
    - customer_summary["first_purchase"]
).dt.days


print("\nCUSTOMER LIFETIME")
print("-" * 70)

print(
    f"Average customer lifetime: "
    f"{customer_summary['customer_lifetime_days'].mean():.2f} days"
)

print(
    f"Maximum customer lifetime: "
    f"{customer_summary['customer_lifetime_days'].max()} days"
)


# --------------------------------------------------
# 9. Customer geographic distribution
# --------------------------------------------------

customer_state_distribution = (
    customer_orders
    .groupby("customer_unique_id")["customer_state"]
    .first()
    .value_counts()
)


print("\nTOP CUSTOMER STATES")
print("-" * 70)

print(
    customer_state_distribution.head(10)
)


# --------------------------------------------------
# 10. Customer revenue
# --------------------------------------------------

order_revenue = (
    order_items
    .groupby("order_id")["price"]
    .sum()
    .reset_index()
)

customer_revenue = customer_orders.merge(
    order_revenue,
    on="order_id",
    how="left"
)


customer_revenue_summary = (
    customer_revenue
    .groupby("customer_unique_id")["price"]
    .sum()
    .sort_values(ascending=False)
)


print("\nTOP 10 CUSTOMERS BY PRODUCT SALES")
print("-" * 70)

print(
    customer_revenue_summary.head(10)
)


# --------------------------------------------------
# 11. Customer revenue statistics
# --------------------------------------------------

print("\nCUSTOMER REVENUE STATISTICS")
print("-" * 70)

print(
    f"Average customer revenue: "
    f"R$ {customer_revenue_summary.mean():,.2f}"
)

print(
    f"Median customer revenue: "
    f"R$ {customer_revenue_summary.median():,.2f}"
)

print(
    f"Maximum customer revenue: "
    f"R$ {customer_revenue_summary.max():,.2f}"
)


# --------------------------------------------------
# 12. Completion
# --------------------------------------------------

print("\n" + "=" * 70)
print("CUSTOMER ANALYSIS COMPLETE")
print("=" * 70)
