import pandas as pd
import plotly.express as px
import streamlit as st

from src.dashboard.theme import (
    SEMANTIC_COLORS,
    render_section_header,
    style_plotly_fig,
)


@st.cache_data
def load_market_basket_data():
    itemsets = pd.read_csv("data/processed/frequent_itemsets_v2.csv")
    rules = pd.read_csv("data/processed/association_rules_v2.csv")
    return itemsets, rules


def show_market_basket():
    render_section_header(
        "Market Basket Analysis",
        "Discover products frequently purchased together and explore association rules (min_support = 0.005)",
    )

    itemsets, rules = load_market_basket_data()

    # 3-Card KPI Strip
    col1, col2, col3 = st.columns(3)
    col1.metric("Frequent Itemsets", f"{len(itemsets):,}")
    col2.metric("Association Rules", f"{len(rules):,}")
    col3.metric("Highest Lift", f"{rules['lift'].max():.2f}")

    st.divider()

    # Asymmetric Top Products + Rule Filter Panel (1.3:1)
    left_col, right_col = st.columns([1.3, 1])

    with left_col:
        single_items = itemsets[itemsets["length"] == 1].copy()
        single_items = single_items.sort_values("support", ascending=False).head(10)
        fig = px.bar(
            single_items.sort_values("support"),
            x="support",
            y="items_name",
            orientation="h",
            title="Top 10 Products by Basket Support",
            color_discrete_sequence=[SEMANTIC_COLORS["association"]],
        )
        style_plotly_fig(fig, height=390)
        st.plotly_chart(fig, use_container_width=True)

    with right_col:
        st.subheader("Rule Filter Controls")
        min_support = st.slider(
            "Minimum Support",
            min_value=0.0,
            max_value=0.05,
            value=0.005,
            step=0.001,
            format="%.3f",
        )
        min_confidence = st.slider(
            "Minimum Confidence",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            format="%.2f",
        )
        filtered_rules = rules[
            (rules["support"] >= min_support)
            & (rules["confidence"] >= min_confidence)
        ].copy()
        st.metric("Rules Matching Filters", f"{len(filtered_rules):,}")
        st.caption(
            "Support represents the proportion of baskets containing a product."
        )

    st.subheader("Top 20 Matching Association Rules (Sorted by Lift)")
    top_rules = filtered_rules.sort_values("lift", ascending=False).head(20)
    display_columns = [
        "antecedents_name",
        "consequents_name",
        "support",
        "confidence",
        "lift",
    ]
    st.dataframe(
        top_rules[display_columns].rename(
            columns={
                "antecedents_name": "Products Purchased Together",
                "consequents_name": "Associated Products",
                "support": "Support",
                "confidence": "Confidence",
                "lift": "Lift",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    with st.expander("How to Interpret Support, Confidence & Lift"):
        st.markdown(
            """
            - **Support:** How frequently the product combination appears across all baskets.
            - **Confidence:** How often the associated product appears when the antecedent products are purchased.
            - **Lift:** How much more frequently the association occurs compared with the associated product's overall frequency.

            A lift greater than 1 indicates a positive association.
            These are associations, not proof of causation.
            """
        )
