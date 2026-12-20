
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

from config import PROCESSED_DIR
from backend.sales_analytics import (
    load_sales_data,
    calculate_sales_metrics,
    monthly_sales_analysis,
    top_products_analysis,
    country_sales_analysis
)
from frontend.style_config import apply_custom_style

st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

apply_custom_style()

# Load data
@st.cache_data
def get_sales_data():
    return load_sales_data()

df = get_sales_data()

# Header
st.title("📊 Sales Analytics Dashboard")
st.caption("Explore revenue, orders, products and country-wise sales.")

st.divider()

# Metrics
metrics = calculate_sales_metrics(df)

st.subheader("Business Overview")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Revenue", f"£{metrics['total_revenue']:,.2f}")
c2.metric("Total Orders", f"{metrics['total_orders']:,}")
c3.metric("Customers", f"{metrics['total_customers']:,}")
c4.metric("Products", f"{metrics['total_products']:,}")
c5.metric("Average Order Value", f"£{metrics['average_order_value']:,.2f}")

st.divider()

# Monthly Sales
st.subheader("📈 Monthly Revenue Trend")

monthly_sales = monthly_sales_analysis(df)

fig_monthly = px.line(
    monthly_sales,
    x="Month",
    y="TotalAmount",
    markers=True,
    title="Monthly Revenue"
)

fig_monthly.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue (£)"
)

st.plotly_chart(fig_monthly, width="stretch")

st.divider()

# Top Products
st.subheader("🏆 Top 10 Products")

top_products = top_products_analysis(df)

fig_products = px.bar(
    top_products.sort_values("TotalAmount"),
    x="TotalAmount",
    y="Description",
    orientation="h",
    title="Top Products by Revenue"
)

fig_products.update_layout(
    xaxis_title="Revenue (£)",
    yaxis_title="Product"
)

st.plotly_chart(fig_products, width="stretch")

st.dataframe(top_products, width="stretch")

st.divider()

# Country Analysis
st.subheader("🌍 Country-wise Sales")

country_sales = country_sales_analysis(df)

fig_country = px.bar(
    country_sales.sort_values("TotalAmount"),
    x="TotalAmount",
    y="Country",
    orientation="h",
    title="Top 10 Countries by Revenue"
)

fig_country.update_layout(
    xaxis_title="Revenue (£)",
    yaxis_title="Country"
)

st.plotly_chart(fig_country, width="stretch")

st.dataframe(country_sales, width="stretch")

st.divider()

# Download
st.subheader("⬇️ Download Sales Data")

csv = monthly_sales.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Monthly Sales CSV",
    data=csv,
    file_name="monthly_sales.csv",
    mime="text/csv"
)

st.caption(
    "Note: Sales analysis uses the cleaned Online Retail dataset. "
    "Revenue values are in GBP (£)."
)
