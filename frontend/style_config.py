import streamlit as st
from pathlib import Path

def apply_custom_style():
    
    css_path = Path(__file__).resolve().parent / "style.css"

    with open(css_path, "r") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )