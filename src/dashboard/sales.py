import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.dashboard.theme import (
    SEMANTIC_COLORS,
    render_section_header,
    style_plotly_fig,
)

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
    render_section_header(
        "Sales & Returns",
        "Detailed historical gross sales performance, geographic concentration, and separate return analysis",
    )

    with st.spinner("Loading sales and returns summaries..."):
        data = load_sales_data()

    metrics = data["metrics"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "Gross Sales",
        f"{metrics['revenue'] / 1e6:.2f}M",
        help=f"Exact Gross Sales: {metrics['revenue']:,.2f}",
    )
    c2.metric("Sales Invoices", f"{metrics['invoices']:,}")
    c3.metric(
        "Return Value",
        f"{metrics['return_value'] / 1e6:.2f}M",
        help=f"Exact Return Value: {metrics['return_value']:,.2f}",
    )
    c4.metric("Return Invoices", f"{metrics['return_invoices']:,}")

    st.divider()

    # Row 1: Temporal Comparison (1:1)
    t_col1, t_col2 = st.columns(2)

    with t_col1:
        fig = px.line(
            data["monthly_sales"],
            x="Month",
            y="Revenue",
            markers=True,
            title="Monthly Gross Sales",
            color_discrete_sequence=[SEMANTIC_COLORS["revenue"]],
        )
        style_plotly_fig(fig, height=370)
        st.plotly_chart(fig, use_container_width=True)

    with t_col2:
        fig = px.bar(
            data["monthly_returns"],
            x="Month",
            y="ReturnValue",
            title="Monthly Return Value (Absolute)",
            color_discrete_sequence=[SEMANTIC_COLORS["returns"]],
        )
        style_plotly_fig(fig, height=370)
        st.plotly_chart(fig, use_container_width=True)

    # Filter bar for Top-N breakdown
    top_n = st.radio(
        "Breakdown Depth",
        [5, 10],
        index=1,
        horizontal=True,
        format_func=lambda n: f"Top {n}",
    )

    # Row 2: Product & Country Breakdown (1:1)
    b_col1, b_col2 = st.columns(2)

    with b_col1:
        top_prod = data["top_products"].nlargest(top_n, "Revenue").sort_values("Revenue")
        fig = px.bar(
            top_prod,
            x="Revenue",
            y="Description",
            orientation="h",
            title=f"Top {top_n} Products by Gross Sales",
            color_discrete_sequence=[SEMANTIC_COLORS["segments"]],
        )
        style_plotly_fig(fig, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with b_col2:
        top_ctry = data["country_sales"].nlargest(top_n, "Revenue").sort_values("Revenue")
        fig = px.bar(
            top_ctry,
            x="Revenue",
            y="Country",
            orientation="h",
            title=f"Top {top_n} Countries by Gross Sales",
            color_discrete_sequence=[SEMANTIC_COLORS["clusters"]],
        )
        style_plotly_fig(fig, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with st.expander("Return Analysis & Methodology"):
        st.write(
            "Returns are calculated separately using the absolute value "
            "of returned quantities multiplied by their recorded prices. "
            "Gross sales exclude cancellation invoices and invalid quantities or prices, "
            "and returns are not subtracted from gross sales."
        )
