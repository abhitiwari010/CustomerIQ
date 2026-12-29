import streamlit as st
import pandas as pd


@st.cache_data
def load_market_basket_data():
    itemsets = pd.read_csv(
        "data/processed/frequent_itemsets_v2.csv"
    )

    rules = pd.read_csv(
        "data/processed/association_rules_v2.csv"
    )

    return itemsets, rules


def show_market_basket():
    st.title("Market Basket Analysis")
    st.write(
        "Discover products frequently purchased together "
        "and explore product association rules."
    )

    itemsets, rules = load_market_basket_data()

    # Key metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Frequent Itemsets", f"{len(itemsets):,}")
    col2.metric("Association Rules", f"{len(rules):,}")
    col3.metric("Highest Lift", f"{rules['lift'].max():.2f}")

    st.divider()

    # Frequent products
    st.subheader("Most Frequently Purchased Products")

    single_items = itemsets[itemsets["length"] == 1].copy()
    single_items = single_items.sort_values(
        "support", ascending=False
    ).head(10)

    st.bar_chart(
        single_items.set_index("items_name")["support"],
        horizontal=True
    )

    st.caption(
        "Support represents the proportion of baskets containing "
        "a product."
    )

    st.divider()

    # Association rule filters
    st.subheader("Product Association Rules")

    col1, col2 = st.columns(2)

    min_support = col1.slider(
        "Minimum Support",
        min_value=0.0,
        max_value=0.05,
        value=0.005,
        step=0.001,
        format="%.3f"
    )

    min_confidence = col2.slider(
        "Minimum Confidence",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.05,
        format="%.2f"
    )

    filtered_rules = rules[
        (rules["support"] >= min_support)
        & (rules["confidence"] >= min_confidence)
    ].copy()

    st.metric("Rules Matching Filters", f"{len(filtered_rules):,}")

    top_rules = filtered_rules.sort_values(
        "lift", ascending=False
    ).head(20)

    display_columns = [
        "antecedents_name",
        "consequents_name",
        "support",
        "confidence",
        "lift"
    ]

    st.dataframe(
        top_rules[display_columns].rename(
            columns={
                "antecedents_name": "Products Purchased Together",
                "consequents_name": "Associated Products",
                "support": "Support",
                "confidence": "Confidence",
                "lift": "Lift"
            }
        ),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("How to Interpret These Results")

    st.markdown(
        """
        - **Support:** How frequently the product combination appears
          across all baskets.
        - **Confidence:** How often the associated product appears
          when the antecedent products are purchased.
        - **Lift:** How much more frequently the association occurs
          compared with the associated product's overall frequency.

        A lift greater than 1 indicates a positive association.
        These are associations, not proof of causation.
        """
    )
