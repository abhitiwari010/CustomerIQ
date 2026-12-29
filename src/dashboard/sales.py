import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/deployment")


@st.cache_data
def load_sales_data():
    with open(DATA / "overview_metrics.json") as f:
        metrics = json.load(f)

    return {
        "metrics": metrics,
        "monthly_sales": pd.read_csv(DATA / "monthly_sales.csv"),
        "monthly_returns": pd.read_csv(DATA / "monthly_returns.csv"),
        "top_products": pd.read_csv(DATA / "top_products.csv"),
        "country_sales": pd.read_csv(DATA / "country_sales.csv"),
    }


def show_sales():
    st.title("Sales & Returns")
    st.caption("Detailed historical sales performance and return analysis")

    with st.spinner("Loading sales and returns summaries..."):
        data = load_sales_data()

    metrics = data["metrics"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Gross Sales", f"{metrics['revenue']:,.2f}")
    c2.metric("Sales Invoices", f"{metrics['invoices']:,}")
    c3.metric("Return Value", f"{metrics['return_value']:,.2f}")
    c4.metric("Return Invoices", f"{metrics['return_invoices']:,}")

    st.divider()

    st.subheader("Monthly Sales Performance")
    fig = px.line(
        data["monthly_sales"],
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Gross Sales",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Monthly Return Value")
    fig = px.bar(
        data["monthly_returns"],
        x="Month",
        y="ReturnValue",
        title="Monthly Returns",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Products by Gross Sales")
    fig = px.bar(
        data["top_products"].sort_values("Revenue"),
        x="Revenue",
        y="Description",
        orientation="h",
        title="Highest Revenue Products",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Countries by Gross Sales")
    fig = px.bar(
        data["country_sales"].sort_values("Revenue"),
        x="Revenue",
        y="Country",
        orientation="h",
        title="Country-wise Sales",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Return Analysis")
    st.write(
        "Returns are calculated separately using the absolute value "
        "of returned quantities multiplied by their recorded prices."
    )

    st.caption(
        "Source: UCI Online Retail II. Gross sales exclude cancellation "
        "invoices and invalid quantities or prices. Returns are not "
        "subtracted from gross sales in these figures."
    )
