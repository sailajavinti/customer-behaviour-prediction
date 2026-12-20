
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

apply_custom_style()


# ==========================================
# PAGE HEADER
# ==========================================

st.title("🛒 Product Associations")

st.markdown(
    "Discover products frequently purchased together "
    "using Market Basket Analysis and the Apriori algorithm."
)

st.divider()


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_association_data():

    itemsets_path = PROCESSED_DIR / "frequent_itemsets.csv"
    rules_path = PROCESSED_DIR / "association_rules.csv"

    itemsets = pd.read_csv(itemsets_path)
    rules = pd.read_csv(rules_path)

    return itemsets, rules


try:
    itemsets, rules = load_association_data()

    # ==========================================
    # OVERVIEW
    # ==========================================

    st.subheader("Association Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Frequent Itemsets",
        f"{len(itemsets):,}"
    )

    col2.metric(
        "Association Rules",
        f"{len(rules):,}"
    )

    col3.metric(
        "Products Analyzed",
        "300"
    )

    st.divider()

    # ==========================================
    # FILTERS
    # ==========================================

    st.subheader("Explore Association Rules")

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        min_confidence = st.slider(
            "Minimum Confidence",
            min_value=0.0,
            max_value=1.0,
            value=0.3,
            step=0.05
        )

    with filter_col2:
        min_lift = st.slider(
            "Minimum Lift",
            min_value=0.0,
            max_value=40.0,
            value=1.0,
            step=0.5
        )

    with filter_col3:
        search_product = st.text_input(
            "Search Product",
            placeholder="Enter product name..."
        )

    filtered_rules = rules.copy()

    filtered_rules = filtered_rules[
        (filtered_rules["confidence"] >= min_confidence)
        & (filtered_rules["lift"] >= min_lift)
    ]

    if search_product.strip():
        filtered_rules = filtered_rules[
            filtered_rules["antecedents"].str.contains(
                search_product,
                case=False,
                na=False
            )
            | filtered_rules["consequents"].str.contains(
                search_product,
                case=False,
                na=False
            )
        ]

    filtered_rules = filtered_rules.sort_values(
        "lift",
        ascending=False
    )

    st.caption(
        f"Showing {len(filtered_rules):,} matching association rules"
    )

    # ==========================================
    # TOP ASSOCIATION RULES
    # ==========================================

    st.subheader("Top Product Associations")

    if not filtered_rules.empty:

        display_rules = filtered_rules[
            [
                "antecedents",
                "consequents",
                "support",
                "confidence",
                "lift"
            ]
        ].head(20).copy()

        display_rules["antecedents"] = (
            display_rules["antecedents"]
            .str.replace(r"[\{\}]", "", regex=True)
        )

        display_rules["consequents"] = (
            display_rules["consequents"]
            .str.replace(r"[\{\}]", "", regex=True)
        )

        display_rules["support"] = (
            display_rules["support"] * 100
        ).round(2)

        display_rules["confidence"] = (
            display_rules["confidence"] * 100
        ).round(2)

        display_rules["lift"] = (
            display_rules["lift"]
        ).round(2)

        display_rules.rename(
            columns={
                "antecedents": "If Customer Buys",
                "consequents": "Likely to Also Buy",
                "support": "Support (%)",
                "confidence": "Confidence (%)",
                "lift": "Lift"
            },
            inplace=True
        )

        st.dataframe(
            display_rules,
            use_container_width=True,
            hide_index=True
        )

        # ==========================================
        # CHARTS
        # ==========================================

        st.divider()
        st.subheader("Association Insights")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            fig_confidence = px.histogram(
                filtered_rules,
                x="confidence",
                nbins=20,
                title="Confidence Distribution",
                labels={
                    "confidence": "Confidence",
                    "count": "Number of Rules"
                },
                color_discrete_sequence=["#3B82F6"]
            )

            fig_confidence.update_layout(height=350)

            st.plotly_chart(
                fig_confidence,
                use_container_width=True
            )

        with chart_col2:

            fig_lift = px.scatter(
                filtered_rules,
                x="confidence",
                y="lift",
                size="support",
                hover_data=["antecedents", "consequents"],
                title="Confidence vs Lift",
                labels={
                    "confidence": "Confidence",
                    "lift": "Lift"
                },
                color="lift",
                color_continuous_scale="Blues"
            )

            fig_lift.update_layout(height=350)

            st.plotly_chart(
                fig_lift,
                use_container_width=True
            )

        # ==========================================
        # DOWNLOAD RULES
        # ==========================================

        st.divider()
        st.subheader("Download Association Results")

        csv_data = filtered_rules.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Association Rules",
            data=csv_data,
            file_name="association_rules.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:
        st.warning(
            "No association rules match the selected filters. "
            "Try lowering the confidence or lift values."
        )

    # ==========================================
    # UNDERSTANDING METRICS
    # ==========================================

    st.divider()
    st.subheader("Understanding Association Metrics")

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        with st.container(border=True):
            st.markdown("### 📊 Support")
            st.write(
                "How frequently two products appear together "
                "in all transactions."
            )

    with metric2:
        with st.container(border=True):
            st.markdown("### 🎯 Confidence")
            st.write(
                "How often the second product is purchased "
                "when the first product is purchased."
            )

    with metric3:
        with st.container(border=True):
            st.markdown("### 📈 Lift")
            st.write(
                "How strongly two products are associated "
                "compared with independent purchasing."
            )
            st.caption("Lift greater than 1 indicates positive association.")

except FileNotFoundError:
    st.error(
        "Association data files not found. "
        "Please run the backend product associations script first."
    )

except Exception as e:
    st.error(f"Unable to load association results: {e}")
