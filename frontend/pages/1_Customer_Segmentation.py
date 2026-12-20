
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Project path
BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

from config import PROCESSED_DIR
from frontend.style_config import apply_custom_style

# Apply common styling
apply_custom_style()


# ==========================================
# PAGE HEADER
# ==========================================

st.title("👥 Customer Segmentation")

st.markdown(
    "Analyze customer purchasing behaviour and identify "
    "valuable customer groups using RFM analysis and K-Means."
)

st.divider()


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_segment_data():
    file_path = PROCESSED_DIR / "customer_segments.csv"
    return pd.read_csv(file_path)


try:
    df = load_segment_data()

    # Segment counts
    segment_counts = df["Segment"].value_counts()

    # ==========================================
    # CUSTOMER OVERVIEW
    # ==========================================

    st.subheader("Customer Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Customers", f"{len(df):,}")
    col2.metric("Champions", f"{segment_counts.get('Champions', 0):,}")
    col3.metric(
        "Hibernating",
        f"{segment_counts.get('Hibernating Customers', 0):,}"
    )
    col4.metric(
        "At-Risk",
        f"{segment_counts.get('Occasional At-Risk Customers', 0):,}"
    )
    col5.metric(
        "Recent Low-Frequency",
        f"{segment_counts.get('Recent Low-Frequency Customers', 0):,}"
    )

    st.divider()

    # ==========================================
    # SEGMENT DISTRIBUTION
    # ==========================================

    st.subheader("Customer Segment Distribution")

    chart_data = (
        df["Segment"]
        .value_counts()
        .rename_axis("Segment")
        .reset_index(name="Customers")
    )

    fig = px.pie(
        chart_data,
        names="Segment",
        values="Customers",
        hole=0.55,
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig.update_traces(
        textinfo="percent",
        textposition="inside",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Customers: %{value:,}<br>"
            "Share: %{percent}<extra></extra>"
        )
    )

    fig.update_layout(
        height=420,
        margin=dict(t=25, b=20, l=20, r=20),
        legend_title_text="Customer Segments",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==========================================
    # CUSTOMER EXPLORER
    # ==========================================

    st.subheader("Explore Customers")

    filter_col, search_col = st.columns([1, 1])

    with filter_col:
        selected_segment = st.selectbox(
            "Filter by Customer Segment",
            ["All Segments"] + sorted(df["Segment"].dropna().unique().tolist())
        )

    with search_col:
        search_id = st.text_input(
            "Search Customer ID",
            placeholder="Enter Customer ID..."
        )

    filtered_df = df.copy()

    if selected_segment != "All Segments":
        filtered_df = filtered_df[
            filtered_df["Segment"] == selected_segment
        ]

    if search_id.strip():
        filtered_df = filtered_df[
            filtered_df["CustomerID"].astype(str).str.contains(
                search_id.strip(),
                case=False,
                na=False
            )
        ]

    st.caption(f"Showing {len(filtered_df):,} matching customers")

    display_columns = [
        col for col in [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "Segment"
        ]
        if col in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================================
    # RFM EXPLANATION
    # ==========================================

    st.subheader("Understanding RFM Analysis")

    rfm1, rfm2, rfm3 = st.columns(3)

    with rfm1:
        with st.container(border=True):
            st.markdown("### 🕒 Recency")
            st.write("How recently did the customer purchase?")
            st.caption("Lower value = More recent purchase")

    with rfm2:
        with st.container(border=True):
            st.markdown("### 🔄 Frequency")
            st.write("How often does the customer purchase?")
            st.caption("Higher value = More frequent purchases")

    with rfm3:
        with st.container(border=True):
            st.markdown("### 💰 Monetary")
            st.write("How much money does the customer spend?")
            st.caption("Higher value = Greater spending (GBP £)")

except FileNotFoundError:
    st.error(
        "Customer segmentation data not found. "
        "Please run the segmentation script first."
    )
