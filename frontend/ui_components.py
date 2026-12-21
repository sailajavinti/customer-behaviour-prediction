
import streamlit as st


def render_header():

    st.html("""
    <div style="
        display:flex;
        align-items:center;
        padding:22px 28px;
        margin-bottom:24px;
        background:linear-gradient(110deg, #172554, #263B63);
        border-radius:16px;
        color:white;
        box-shadow:0 5px 18px rgba(15,23,42,0.12);
        gap:16px;
    ">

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
    """)


def render_footer():

    st.html("""
    <div style="
        margin-top:55px;
        padding:25px 15px;
        background:#172554;
        border-radius:14px;
        text-align:center;
        color:white;
    ">

        <div style="
            font-size:15px;
            font-weight:700;
            margin-bottom:8px;
        ">
            Customer Behaviour & Purchase Prediction System
        </div>

        <div style="
            font-size:12px;
            color:#CBD5E1;
            margin-bottom:12px;
        ">
            Developed using Python, Machine Learning and Streamlit
        </div>

        <div style="
            font-size:11px;
            color:#94A3B8;
        ">
            © 2026 Customer Intelligence. All Rights Reserved.
        </div>

    </div>
    """)
