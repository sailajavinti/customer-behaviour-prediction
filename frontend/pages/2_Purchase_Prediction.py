
import sys
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# Project path
BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

from config import MODELS_DIR
from frontend.style_config import apply_custom_style

apply_custom_style()


# ==========================================
# LOAD TRAINED MODELS
# ==========================================

@st.cache_resource
def load_models():
    logistic_model = joblib.load(
        MODELS_DIR / "purchase_logistic_model.pkl"
    )

    random_forest_model = joblib.load(
        MODELS_DIR / "purchase_random_forest_model.pkl"
    )

    return logistic_model, random_forest_model


logistic_model, random_forest_model = load_models()


# ==========================================
# PAGE HEADER
# ==========================================

st.title("🎯 Customer Purchase Prediction")

st.markdown(
    "Predict whether a website visitor is likely to make a purchase "
    "based on their browsing session behaviour."
)

st.divider()

st.subheader("Prediction Model")

model_choice = st.selectbox(
    "Choose Machine Learning Model",
    ["Random Forest", "Logistic Regression"]
)

if model_choice == "Random Forest":
    st.caption("Selected model: Random Forest Classifier")
else:
    st.caption("Selected model: Logistic Regression Classifier")


# ==========================================
# BROWSING ACTIVITY
# ==========================================

st.divider()
st.subheader("🌐 Website Browsing Activity")

st.caption("Enter details about the visitor's website activity.")

col1, col2 = st.columns(2)

with col1:
    administrative = st.number_input(
        "Administrative Pages",
        min_value=0,
        value=0
    )

    administrative_duration = st.number_input(
        "Administrative Duration",
        min_value=0.0,
        value=0.0
    )

    informational = st.number_input(
        "Informational Pages",
        min_value=0,
        value=0
    )

    informational_duration = st.number_input(
        "Informational Duration",
        min_value=0.0,
        value=0.0
    )

with col2:
    product_related = st.number_input(
        "Product Related Pages",
        min_value=0,
        value=0
    )

    product_related_duration = st.number_input(
        "Product Related Duration",
        min_value=0.0,
        value=0.0
    )

    bounce_rates = st.number_input(
        "Bounce Rate",
        min_value=0.0,
        max_value=1.0,
        value=0.0
    )

    exit_rates = st.number_input(
        "Exit Rate",
        min_value=0.0,
        max_value=1.0,
        value=0.0
    )


# ==========================================
# SESSION INFORMATION
# ==========================================

st.divider()
st.subheader("⚙️ Session Information")

col3, col4 = st.columns(2)

with col3:
    special_day = st.number_input(
        "Special Day",
        min_value=0.0,
        max_value=1.0,
        value=0.0
    )

    month = st.selectbox(
        "Month",
        [
            "Jan", "Feb", "Mar", "Apr", "May", "June",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]
    )

    operating_systems = st.number_input(
        "Operating Systems",
        min_value=1,
        value=2
    )

    browser = st.number_input(
        "Browser",
        min_value=1,
        value=2
    )

with col4:
    region = st.number_input(
        "Region",
        min_value=1,
        value=1
    )

    traffic_type = st.number_input(
        "Traffic Type",
        min_value=1,
        value=2
    )

    visitor_type = st.selectbox(
        "Visitor Type",
        ["Returning_Visitor", "New_Visitor", "Other"]
    )

    weekend = st.selectbox(
        "Weekend",
        [False, True],
        format_func=lambda x: "Yes" if x else "No"
    )


# ==========================================
# PREDICTION
# ==========================================

st.divider()

st.subheader("Generate Prediction")

st.write(
    "Click the button below to analyze the visitor's browsing session."
)

if st.button(
    "🔍 Predict Purchase",
    type="primary",
    use_container_width=True
):

    # Select model
    if model_choice == "Random Forest":
        selected_model = random_forest_model
        threshold = 0.3
    else:
        selected_model = logistic_model
        threshold = 0.5

    # Prepare input data
    input_data = pd.DataFrame([{
        "Administrative": administrative,
        "Administrative_Duration": administrative_duration,
        "Informational": informational,
        "Informational_Duration": informational_duration,
        "ProductRelated": product_related,
        "ProductRelated_Duration": product_related_duration,
        "BounceRates": bounce_rates,
        "ExitRates": exit_rates,
        "SpecialDay": special_day,
        "Month": month,
        "OperatingSystems": operating_systems,
        "Browser": browser,
        "Region": region,
        "TrafficType": traffic_type,
        "VisitorType": visitor_type,
        "Weekend": weekend
    }])

    # Predict
    probability = selected_model.predict_proba(input_data)[0][1]

    prediction = probability >= threshold

    # ==========================================
    # DISPLAY RESULTS
    # ==========================================

    st.divider()
    st.subheader("📊 Prediction Results")

    result_col1, result_col2 = st.columns(2)

    with result_col1:
        st.metric(
            "Purchase Score",
            f"{probability * 100:.2f}%"
        )

    with result_col2:
        st.metric(
            "Decision Threshold",
            f"{threshold * 100:.0f}%"
        )

    st.progress(float(probability))

    if prediction:
        st.success(
            "Purchase Predicted: This visitor is likely to make a purchase."
        )
    else:
        st.warning(
            "No Purchase Predicted: This visitor is less likely to make a purchase."
        )

    st.caption(
        "The purchase score is the model's estimated probability. "
        "It is not necessarily a calibrated real-world probability."
    )

    with st.expander("View Submitted Session Details"):
        st.dataframe(
            input_data,
            use_container_width=True,
            hide_index=True
        )
