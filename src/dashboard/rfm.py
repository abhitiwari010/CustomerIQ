from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.dashboard.theme import (
    ACCENT_PALETTE,
    SEMANTIC_COLORS,
    render_section_header,
    style_plotly_fig,
)

DATA = Path("data/processed/rfm_customers.csv")


@st.cache_data
def load_rfm_data():
    return pd.read_csv(DATA)


def show_rfm():
    render_section_header(
        "RFM Customer Intelligence",
        "Recency, Frequency, and Monetary scoring across identified customers",
    )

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

    # Primary Segmentation Grid (1.3:1)
    seg_col, score_col = st.columns([1.3, 1])

    with seg_col:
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
            title="Customer Distribution by RFM Segment",
            color_discrete_sequence=ACCENT_PALETTE,
        )
        style_plotly_fig(fig, height=390)
        st.plotly_chart(fig, use_container_width=True)

    with score_col:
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
            color_discrete_sequence=[SEMANTIC_COLORS["segments"]],
        )
        style_plotly_fig(fig, height=390)
        st.plotly_chart(fig, use_container_width=True)

    # Value Scatter Grid (1:1)
    col1, col2 = st.columns(2)

    with col1:
        fig = px.scatter(
            df,
            x="Recency",
            y="Monetary",
            color="Segment",
            hover_data=["Customer ID", "Frequency"],
            title="Recency vs Monetary Value",
            color_discrete_sequence=ACCENT_PALETTE,
        )
        style_plotly_fig(fig, height=380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.scatter(
            df,
            x="Frequency",
            y="Monetary",
            color="Segment",
            hover_data=["Customer ID", "Recency"],
            title="Frequency vs Monetary Value",
            color_discrete_sequence=ACCENT_PALETTE,
        )
        style_plotly_fig(fig, height=380)
        st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("Customer Explorer")

    f_col1, f_col2 = st.columns([1.2, 1.8])
    segments = ["All"] + sorted(df["Segment"].dropna().unique().tolist())
    with f_col1:
        selected_segment = st.selectbox("Filter by customer segment", segments)
    with f_col2:
        search_id = st.text_input("Search Customer ID")

    filtered = df.copy()
    if selected_segment != "All":
        filtered = filtered[filtered["Segment"] == selected_segment]
    if search_id.strip():
        filtered = filtered[
            filtered["Customer ID"].astype(str).str.contains(
                search_id.strip(), na=False
            )
        ]

    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.caption(f"Showing {len(filtered):,} customers")

    with st.expander("Segment Business Recommendations"):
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
