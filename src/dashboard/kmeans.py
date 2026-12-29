from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/processed/kmeans_customer_segments.csv")


@st.cache_data
def load_kmeans_data():
    return pd.read_csv(DATA)


def show_kmeans():
    st.title("K-Means Customer Segmentation")
    st.caption("Explore five customer groups identified using K-Means clustering")

    df = load_kmeans_data()

    total_customers = df["Customer ID"].nunique()
    total_clusters = df["Cluster"].nunique()
    avg_frequency = df["Frequency"].mean()
    avg_monetary = df["Monetary"].mean()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Customer Clusters", total_clusters)
    c3.metric("Average Frequency", f"{avg_frequency:.2f}")
    c4.metric("Average Monetary Value", f"{avg_monetary:,.2f}")

    st.divider()

    st.subheader("Customer Distribution by Cluster")

    cluster_counts = (
        df.groupby(["Cluster", "Cluster_Name"])
        .size()
        .reset_index(name="Customers")
        .sort_values("Customers", ascending=False)
    )

    fig = px.bar(
        cluster_counts,
        x="Cluster_Name",
        y="Customers",
        color="Cluster_Name",
        text="Customers",
        title="Number of Customers in Each Cluster",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cluster Performance Comparison")

    cluster_profile = (
        df.groupby(["Cluster", "Cluster_Name"], as_index=False)
        .agg(
            Customers=("Customer ID", "nunique"),
            Average_Recency=("Recency", "mean"),
            Average_Frequency=("Frequency", "mean"),
            Average_Monetary=("Monetary", "mean"),
            Median_Monetary=("Monetary", "median"),
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            cluster_profile,
            x="Cluster_Name",
            y="Average_Monetary",
            color="Cluster_Name",
            title="Average Monetary Value by Cluster",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            cluster_profile,
            x="Cluster_Name",
            y="Average_Frequency",
            color="Cluster_Name",
            title="Average Purchase Frequency by Cluster",
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recency vs Monetary Value")

    fig = px.scatter(
        df,
        x="Recency",
        y="Monetary",
        color="Cluster_Name",
        hover_data=["Customer ID", "Frequency", "Cluster"],
        log_y=True,
        title="Customer Distribution Across Clusters",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cluster Profile Table")

    st.dataframe(
        cluster_profile.round(2),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("Customer Explorer")

    cluster_options = ["All"] + sorted(
        df["Cluster_Name"].dropna().unique().tolist()
    )

    selected_cluster = st.selectbox(
        "Filter by cluster",
        cluster_options,
    )

    filtered = df.copy()

    if selected_cluster != "All":
        filtered = filtered[
            filtered["Cluster_Name"] == selected_cluster
        ]

    search_id = st.text_input("Search Customer ID")

    if search_id.strip():
        filtered = filtered[
            filtered["Customer ID"].astype(str).str.contains(
                search_id.strip(), na=False
            )
        ]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(f"Showing {len(filtered):,} customers")

    st.divider()

    st.subheader("Cluster Interpretation")

    interpretations = {
        "VIP Champions": (
            "High-value customers with strong purchasing activity. "
            "Prioritize retention, rewards and personalized experiences."
        ),
        "Loyal Core Buyers": (
            "Established customers who contribute consistently. "
            "Encourage repeat purchases and cross-selling."
        ),
        "Recent Occasional Buyers": (
            "Customers with relatively recent but less frequent purchases. "
            "Encourage their next purchase."
        ),
        "At-Risk Lapsed Regulars": (
            "Previously active customers who have become less recent. "
            "Consider targeted reactivation campaigns."
        ),
        "Hibernating Low-Value": (
            "Customers with low historical engagement and value. "
            "Use low-cost win-back campaigns."
        ),
    }

    for cluster_name in cluster_profile["Cluster_Name"]:
        if cluster_name in interpretations:
            st.markdown(
                f"**{cluster_name}:** {interpretations[cluster_name]}"
            )

    st.caption(
        "Source: UCI Online Retail II. Cluster assignments and labels "
        "are loaded from the existing K-Means analysis output."
    )
