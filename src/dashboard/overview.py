import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/deployment")


@st.cache_data
def load_overview_data():
    with open(DATA / "overview_metrics.json") as f:
        metrics = json.load(f)

    monthly_sales = pd.read_csv(DATA / "monthly_sales.csv")
    clusters = pd.read_csv(DATA / "cluster_counts.csv")

    return {
        **metrics,
        "monthly_sales": monthly_sales,
        "clusters": clusters,
    }


def show_overview():
    st.title("Executive Overview")
    st.caption("Historical sales and customer performance")

    data = load_overview_data()

    c1, c2, c3 = st.columns(3)
    c1.metric("Gross Sales", f"{data['revenue']:,.2f}")
    c2.metric("Transactions", f"{data['invoices']:,}")
    c3.metric("Identified Customers", f"{data['customers']:,}")

    c4, c5 = st.columns(2)
    c4.metric("Return Invoices", f"{data['return_invoices']:,}")
    c5.metric("Return Value", f"{data['return_value']:,.2f}")

    st.divider()
    st.subheader("Monthly Sales Trend")

    fig = px.line(
        data["monthly_sales"],
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Gross Sales",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Segmentation")

    fig = px.bar(
        data["clusters"],
        x="Cluster_Name",
        y="Customers",
        color="Cluster_Name",
        title="Customers by K-Means Segment",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Source: UCI Online Retail II. Gross sales = Quantity × Price. "
        "Returns are calculated separately. Purchase prediction uses "
        "a separate dataset."
    )
