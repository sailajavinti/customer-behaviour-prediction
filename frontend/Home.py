
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Customer Intelligence",
    page_icon="🛍️",
    layout="wide"
)

# Load CSS
css_path = Path(__file__).parent / "style.css"

with open(css_path, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Header
header_col1, header_col2 = st.columns([3, 1])

with header_col1:
    st.markdown("# 🛍️ Customer Intelligence Platform")
    st.caption(
        "Understand Customers • Predict Purchases • Discover Insights"
    )

with header_col2:
    st.markdown("**PROJECT DASHBOARD**")
    st.caption("December 2026")

st.divider()

# Welcome
st.title("Welcome to Customer Analytics 👋")

st.write(
    "Explore customer behaviour, identify valuable customer "
    "segments and understand purchasing patterns."
)

st.write("")

# Module cards
st.subheader("Explore Our Modules")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### 👥 Customer Segmentation")
        st.write(
            "Group customers using RFM analysis "
            "and K-Means clustering."
        )

with col2:
    with st.container(border=True):
        st.markdown("### 🎯 Purchase Prediction")
        st.write(
            "Predict website visitors' purchase "
            "behaviour using machine learning."
        )

col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.markdown("### 🛒 Product Associations")
        st.write(
            "Discover products frequently purchased "
            "together using association rules."
        )

with col4:
    with st.container(border=True):
        st.markdown("### 📊 Sales Analytics")
        st.write(
            "Explore sales trends and business insights."
        )

st.divider()

# Technology
st.subheader("Technology Stack")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Frontend", "Streamlit")
c2.metric("Language", "Python")
c3.metric("Machine Learning", "Scikit-learn")
c4.metric("Visualization", "Plotly")

# Footer
st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:20px; color:gray;">
        <b>Customer Behaviour & Purchase Prediction System</b>
        <p>Developed using Python, Machine Learning and Streamlit</p>
        <p>© 2026 All Rights Reserved</p>
    </div>
    """,
    unsafe_allow_html=True
)
