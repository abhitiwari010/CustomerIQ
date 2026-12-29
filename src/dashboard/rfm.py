from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/processed/rfm_customers.csv")


@st.cache_data
def load_rfm_data():
    return pd.read_csv(DATA)


def show_rfm():
    st.title("RFM Customer Intelligence")
    st.caption("Understand customer value, purchasing frequency and recency")

    df = load_rfm_data()

    total_customers = df["Customer ID"].nunique()
    avg_recency = df["Recency"].mean()
    avg_frequency = df["Frequency"].mean()
    total_monetary = df["Monetary"].sum()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Average Recency", f"{avg_recency:.1f} days")
    c3.metric("Average Frequency", f"{avg_frequency:.1f}")
    c4.metric("Total Customer Value", f"{total_monetary:,.2f}")

    st.divider()

    st.subheader("Customer Distribution by RFM Segment")

    segment_counts = (
        df["Segment"]
        .value_counts()
        .rename_axis("Segment")
        .reset_index(name="Customers")
    )

    fig = px.bar(
        segment_counts.sort_values("Customers"),
        x="Customers",
        y="Segment",
        orientation="h",
        color="Segment",
        title="Number of Customers in Each Segment",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Value Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.scatter(
            df,
            x="Recency",
            y="Monetary",
            color="Segment",
            hover_data=["Customer ID", "Frequency"],
            title="Recency vs Monetary Value",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.scatter(
            df,
            x="Frequency",
            y="Monetary",
            color="Segment",
            hover_data=["Customer ID", "Recency"],
            title="Frequency vs Monetary Value",
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("RFM Score Distribution")

    score_counts = (
        df["RFM_Score"]
        .value_counts()
        .sort_index()
        .rename_axis("RFM Score")
        .reset_index(name="Customers")
    )

    fig = px.bar(
        score_counts,
        x="RFM Score",
        y="Customers",
        title="Customer Count by Combined RFM Score",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Customer Explorer")

    segments = ["All"] + sorted(df["Segment"].dropna().unique().tolist())
    selected_segment = st.selectbox("Filter by customer segment", segments)

    filtered = df.copy()

    if selected_segment != "All":
        filtered = filtered[filtered["Segment"] == selected_segment]

    search_id = st.text_input("Search Customer ID")

    if search_id.strip():
        filtered = filtered[
            filtered["Customer ID"].astype(str).str.contains(
                search_id.strip(), na=False
            )
        ]

    st.dataframe(filtered, use_container_width=True, hide_index=True)

    st.caption(f"Showing {len(filtered):,} customers")

    st.divider()

    st.subheader("Business Recommendations")

    recommendations = {
        "Champions": "Reward loyal high-value customers and encourage referrals.",
        "Loyal Customers": "Use loyalty benefits and personalized product recommendations.",
        "Big Spenders": "Offer premium products and exclusive experiences.",
        "At Risk": "Use targeted reactivation campaigns to bring customers back.",
        "Hibernating": "Try low-cost win-back campaigns before spending heavily.",
        "Potential Loyalists": "Encourage repeat purchases through relevant offers.",
        "New Customers": "Improve onboarding and encourage a second purchase.",
        "Need Attention": "Use personalized communication to strengthen engagement.",
        "About to Sleep": "Send timely reminders and relevant incentives.",
    }

    for segment, recommendation in recommendations.items():
        if segment in df["Segment"].values:
            st.markdown(f"**{segment}:** {recommendation}")

    st.caption(
        "Source: UCI Online Retail II. RFM scores and customer segments "
        "are loaded from the existing RFM analysis output."
    )
