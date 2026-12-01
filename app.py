from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "cleaned"

st.set_page_config(page_title="Olist Commerce Insights", page_icon="🛍️", layout="wide")

COLORS = ["#167D68", "#55A28E", "#8ABCAF", "#D2A45E", "#D97859"]


@st.cache_data(show_spinner="Loading the prepared Olist data…")
def load_data():
    required = {
        "orders": "orders.csv",
        "items": "order_items.csv",
        "products": "products.csv",
        "customers": "customers.csv",
        "reviews": "reviews.csv",
        "translations": "category_translation.csv",
    }
    missing = [filename for filename in required.values() if not (DATA / filename).exists()]
    if missing:
        raise FileNotFoundError("Missing cleaned data files: " + ", ".join(missing))

    orders = pd.read_csv(DATA / required["orders"], parse_dates=["order_purchase_timestamp", "order_delivered_customer_date", "order_estimated_delivery_date"])
    items = pd.read_csv(DATA / required["items"], usecols=["order_id", "product_id", "price", "freight_value"])
    products = pd.read_csv(DATA / required["products"], usecols=["product_id", "product_category_name"])
    customers = pd.read_csv(DATA / required["customers"], usecols=["customer_id", "customer_unique_id", "customer_state"])
    reviews = pd.read_csv(DATA / required["reviews"], usecols=["order_id", "review_score"])
    translations = pd.read_csv(DATA / required["translations"])

    orders = orders.merge(customers, on="customer_id", how="left")
    # Aggregate to one row per order before joining to avoid duplicating item sales.
    review_by_order = reviews.groupby("order_id", as_index=False)["review_score"].mean()
    orders = orders.merge(review_by_order, on="order_id", how="left")
    items = items.merge(products, on="product_id", how="left")
    items = items.merge(translations, on="product_category_name", how="left")
    items["category"] = (
        items["product_category_name_english"]
        .fillna(items["product_category_name"])
        .fillna("Unknown")
        .astype(str)
        .str.replace("_", " ", regex=False)
        .str.title()
    )
    return orders, items


def money(value):
    return f"R$ {value:,.0f}"


def amount_compact(value):
    if abs(value) >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    if abs(value) >= 1_000:
        return f"{value / 1_000:.1f}K"
    return f"{value:,.0f}"


st.markdown("<div style='padding: 0.6rem 0 0.1rem; color:#167D68; font-weight:700; letter-spacing:.08em'>OLIST · BRAZILIAN E-COMMERCE · 2016–2018</div>", unsafe_allow_html=True)
st.title("Commerce, viewed clearly.")
st.caption("A business intelligence overview of sales, customers, products, delivery, and customer feedback.")

try:
    orders, items = load_data()
except (FileNotFoundError, ValueError) as exc:
    st.error(str(exc))
    st.info("Download the Olist source files, place them in data/raw/, then run python/04_data_cleaning.py.")
    st.stop()

valid_dates = orders["order_purchase_timestamp"].dropna()
if valid_dates.empty:
    st.error("No usable order purchase dates were found in data/cleaned/orders.csv.")
    st.stop()

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()
with st.sidebar:
    st.markdown("## Filters")
    date_range = st.date_input("Order purchase dates", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    states = sorted(orders["customer_state"].dropna().astype(str).unique().tolist())
    selected_states = st.multiselect("Customer state", states, placeholder="All states")

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

mask = orders["order_purchase_timestamp"].dt.date.between(start_date, end_date)
if selected_states:
    mask &= orders["customer_state"].isin(selected_states)
filtered_orders = orders.loc[mask].copy()
filtered_items = items.merge(filtered_orders[["order_id"]], on="order_id", how="inner")

if filtered_orders.empty:
    st.warning("No orders match these filters. Adjust the date range or state selection.")
    st.stop()

sales = filtered_items["price"].sum()
freight = filtered_items["freight_value"].sum()
order_count = filtered_orders["order_id"].nunique()
customer_count = filtered_orders["customer_unique_id"].nunique()
aov = sales / order_count if order_count else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Product sales (R$)", amount_compact(sales))
k2.metric("Orders", f"{order_count:,}")
k3.metric("Avg. order value", money(aov))
k4.metric("Customers", f"{customer_count:,}")
k5.metric("Freight (R$)", amount_compact(freight))
st.caption(f"Showing {start_date:%d %b %Y} – {end_date:%d %b %Y}. Product sales exclude freight. Item-level coverage is incomplete in the final months of 2018.")

sales_tab, product_tab, delivery_tab, customer_tab = st.tabs(["Sales", "Products", "Delivery & reviews", "Customers"])

with sales_tab:
    left, right = st.columns([1.65, 1])
    with left:
        daily = filtered_orders[["order_id", "order_purchase_timestamp"]].merge(
            filtered_items.groupby("order_id", as_index=False)["price"].sum(), on="order_id", how="left"
        )
        daily["month"] = daily["order_purchase_timestamp"].dt.to_period("M").dt.to_timestamp()
        trend = daily.groupby("month", as_index=False).agg(product_sales=("price", "sum"), orders=("order_id", "nunique"))
        fig = px.line(trend, x="month", y="product_sales", markers=True, color_discrete_sequence=COLORS, labels={"month": "Month", "product_sales": "Product sales (R$)"})
        fig.update_layout(margin=dict(l=10, r=10, t=20, b=10), hovermode="x unified")
        st.subheader("Sales over time")
        st.plotly_chart(fig, width="stretch")
    with right:
        status = filtered_orders["order_status"].value_counts().rename_axis("status").reset_index(name="orders")
        fig = px.pie(status, names="status", values="orders", hole=.62, color_discrete_sequence=COLORS)
        fig.update_layout(margin=dict(l=10, r=10, t=20, b=10), legend_title="Order status")
        st.subheader("Order status")
        st.plotly_chart(fig, width="stretch")
    st.subheader("Monthly order summary")
    st.dataframe(trend.assign(product_sales=trend["product_sales"].round(2)), hide_index=True, width="stretch")

with product_tab:
    category = filtered_items.groupby("category", as_index=False).agg(product_sales=("price", "sum"), items=("product_id", "count"))
    category = category.sort_values("product_sales", ascending=False).head(15)
    fig = px.bar(category.sort_values("product_sales"), x="product_sales", y="category", orientation="h", color="product_sales", color_continuous_scale=["#DCEBE5", "#167D68"], labels={"product_sales": "Product sales (R$)", "category": "Category"})
    fig.update_layout(margin=dict(l=10, r=10, t=20, b=10), coloraxis_showscale=False)
    st.subheader("Top categories by product sales")
    st.plotly_chart(fig, width="stretch")
    st.dataframe(category.rename(columns={"category": "Category", "product_sales": "Product sales (R$)", "items": "Items sold"}), hide_index=True, width="stretch")

with delivery_tab:
    delivered = filtered_orders.loc[filtered_orders["order_status"].eq("delivered")].copy()
    delivered["days_to_deliver"] = (delivered["order_delivered_customer_date"] - delivered["order_purchase_timestamp"]).dt.total_seconds() / 86400
    delivered["delivery_result"] = "On time"
    has_estimate = delivered["order_estimated_delivery_date"].notna() & delivered["order_delivered_customer_date"].notna()
    delivered.loc[has_estimate & (delivered["order_delivered_customer_date"] > delivered["order_estimated_delivery_date"]), "delivery_result"] = "Late"
    rate = (delivered.loc[has_estimate, "delivery_result"].eq("On time").mean() * 100) if has_estimate.any() else float("nan")
    avg_days = delivered["days_to_deliver"].mean()
    a, b, c = st.columns(3)
    a.metric("Delivered orders", f"{len(delivered):,}")
    b.metric("On-time rate", f"{rate:.1f}%" if pd.notna(rate) else "N/A")
    c.metric("Avg. delivery time", f"{avg_days:.1f} days" if pd.notna(avg_days) else "N/A")
    left, right = st.columns(2)
    with left:
        result_counts = delivered["delivery_result"].value_counts().rename_axis("result").reset_index(name="orders")
        fig = px.pie(result_counts, names="result", values="orders", hole=.6, color_discrete_sequence=COLORS, title="Delivered orders with an estimate")
        st.plotly_chart(fig, width="stretch")
    with right:
        review_summary = filtered_orders.dropna(subset=["review_score"])
        fig = px.histogram(review_summary, x="review_score", nbins=5, color_discrete_sequence=["#167D68"], labels={"review_score": "Review score"}, title="Review score distribution")
        fig.update_layout(bargap=.2)
        st.plotly_chart(fig, width="stretch")
    st.caption("The on-time rate uses delivered orders with both actual and estimated delivery dates. Unavailable estimates are excluded.")

with customer_tab:
    customer_orders = filtered_orders.groupby("customer_unique_id", as_index=False).agg(orders=("order_id", "nunique"), state=("customer_state", "first"))
    repeat_rate = customer_orders["orders"].gt(1).mean() * 100 if len(customer_orders) else 0
    a, b = st.columns(2)
    a.metric("Customers with 2+ orders in this selection", f"{repeat_rate:.1f}%")
    b.metric("Unique customers", f"{len(customer_orders):,}")
    freq = customer_orders["orders"].value_counts().sort_index().rename_axis("orders_per_customer").reset_index(name="customers")
    fig = px.bar(freq, x="orders_per_customer", y="customers", color_discrete_sequence=["#167D68"], labels={"orders_per_customer": "Orders per customer", "customers": "Customers"})
    fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
    st.subheader("Purchase frequency")
    st.plotly_chart(fig, width="stretch")

st.divider()
st.caption("Source: Brazilian E-Commerce Public Dataset by Olist · Historical records from 2016–2018 · Amounts in Brazilian reais (R$) · Data: CC BY-NC-SA 4.0.")

