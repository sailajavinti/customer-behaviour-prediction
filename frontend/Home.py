import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))


import streamlit as st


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




# Professional Dashboard Header
st.html("""
<div style="
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:22px 28px;
    margin-bottom:24px;
    background:linear-gradient(110deg, #172554, #263B63);
    border-radius:16px;
    color:white;
    box-shadow:0 5px 18px rgba(15,23,42,0.12);
    flex-wrap:wrap;
    gap:16px;
">
    <div style="display:flex; align-items:center; gap:16px;">
        <div style="
            width:50px;
            height:50px;
            display:flex;
            align-items:center;
            justify-content:center;
            background:rgba(255,255,255,0.14);
            border:1px solid rgba(255,255,255,0.2);
            border-radius:13px;
            font-size:25px;
        ">🛍️</div>

        <div>
            <div style="
                font-size:23px;
                font-weight:700;
                letter-spacing:-0.5px;
            ">Customer Intelligence</div>

            <div style="
                font-size:12px;
                color:#CBD5E1;
                margin-top:5px;
            ">Understand Customers. Predict Purchases. Grow Smarter.</div>
        </div>
    </div>

    <div style="
        display:flex;
        align-items:center;
        gap:11px;
        background:rgba(255,255,255,0.10);
        padding:9px 15px;
        border-radius:12px;
        border:1px solid rgba(255,255,255,0.14);
    ">
        <div style="
            width:36px;
            height:36px;
            border-radius:50%;
            background:#DCEAFE;
            color:#1E3A8A;
            display:flex;
            align-items:center;
            justify-content:center;
            font-weight:700;
            font-size:16px;
        ">A</div>

        <div>
            <div style="font-size:13px; font-weight:600;">
                Admin
            </div>
            <div style="font-size:10px; color:#CBD5E1;">
                Dashboard
            </div>
        </div>
    </div>
</div>
""")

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



BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))



from frontend.ui_components import render_header, render_footer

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

# Shared Header
render_header()

# Welcome
st.title("Welcome to Customer Analytics 👋")

st.write(
    "Explore customer behaviour, identify valuable customer "
    "segments and understand purchasing patterns."
)

# Module Cards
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

# Technology Stack
st.subheader("Technology Stack")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Frontend", "Streamlit")
c2.metric("Language", "Python")
c3.metric("Machine Learning", "Scikit-learn")
c4.metric("Visualization", "Plotly")

# Shared Footer
render_footer()
