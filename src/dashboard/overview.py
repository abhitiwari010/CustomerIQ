import json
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

DATA = Path("data/deployment")
RULES_PATH = Path("data/processed/association_rules_v2.csv")


@st.cache_data
def load_overview_data():
    with open(DATA / "overview_metrics.json") as f:
        metrics = json.load(f)

    monthly_sales = pd.read_csv(DATA / "monthly_sales.csv")
    clusters = pd.read_csv(DATA / "cluster_counts.csv")
    rules = pd.read_csv(RULES_PATH) if RULES_PATH.exists() else pd.DataFrame()

    return {
        **metrics,
        "monthly_sales": monthly_sales,
        "clusters": clusters,
        "rules": rules,
    }


def show_overview():
    render_section_header(
        "Executive Overview",
        "Gross sales, customer segmentation, and product association highlights from UCI Online Retail II",
    )

    data = load_overview_data()
    monthly_df = data["monthly_sales"].copy()
    clusters_df = data["clusters"].copy()
    rules_df = data["rules"]

    # Global Period Filter
    available_years = sorted(monthly_df["Month"].astype(str).str[:4].unique().tolist())
    filter_col1, filter_col2 = st.columns([1.2, 3])
    with filter_col1:
        selected_year = st.selectbox(
            "Filter Trend by Year",
            ["All Years"] + available_years,
        )
    if selected_year != "All Years":
        filtered_monthly = monthly_df[
            monthly_df["Month"].astype(str).str.startswith(selected_year)
        ].copy()
    else:
        filtered_monthly = monthly_df

    # 4-Card Executive KPI Strip (real calculated totals)
    gross_sales = float(data["revenue"])
    return_value = float(data["return_value"])
    return_rate_pct = (return_value / gross_sales * 100) if gross_sales else 0.0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "Gross Sales",
        f"{gross_sales / 1e6:.2f}M",
        help=f"Exact Gross Sales: {gross_sales:,.2f}",
    )
    c2.metric("Sales Invoices", f"{data['invoices']:,}")
    c3.metric("Identified Customers", f"{data['customers']:,}")
    c4.metric(
        "Return Value",
        f"{return_value / 1e6:.2f}M",
        delta=f"{return_rate_pct:.2f}% of gross sales",
        delta_color="off",
        help=f"Exact Return Value: {return_value:,.2f}",
    )

    st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)

    # Primary Analytics Grid (2:1) -> Revenue Trend + Computed Business Insights Panel
    left_col, right_col = st.columns([2, 1])

    with left_col:
        fig = px.line(
            filtered_monthly,
            x="Month",
            y="Revenue",
            markers=True,
            title=f"Monthly Gross Sales ({selected_year})",
            color_discrete_sequence=[SEMANTIC_COLORS["revenue"]],
        )
        fig.update_traces(line=dict(width=2.8), marker=dict(size=7))
        style_plotly_fig(fig, height=390)
        st.plotly_chart(fig, use_container_width=True)

    with right_col:
        peak_row = filtered_monthly.loc[filtered_monthly["Revenue"].idxmax()]
        top_cluster = clusters_df.loc[clusters_df["Customers"].idxmax()]
        total_cluster_cust = int(clusters_df["Customers"].sum())
        top_cluster_pct = (
            top_cluster["Customers"] / total_cluster_cust * 100
            if total_cluster_cust
            else 0.0
        )

        top_rule_html = ""
        if not rules_df.empty:
            best_rule = rules_df.sort_values("lift", ascending=False).iloc[0]
            top_rule_html = (
                f'<div class="ciq-insight-item" style="border-left-color: {SEMANTIC_COLORS["association"]};">'
                f'<p class="ciq-insight-label">Highest-Lift Product Pair</p>'
                f'<p class="ciq-insight-value">{best_rule["antecedents_name"]} → {best_rule["consequents_name"]} (Lift {best_rule["lift"]:.1f}x)</p>'
                f"</div>"
            )

        st.markdown(
            f"""
            <div class="ciq-insight-panel">
                <p class="ciq-insight-title">Key Data Insights</p>
                <div class="ciq-insight-item" style="border-left-color: {SEMANTIC_COLORS["revenue"]};">
                    <p class="ciq-insight-label">Peak Gross Sales Month</p>
                    <p class="ciq-insight-value">{peak_row["Month"]} — {peak_row["Revenue"]:,.2f}</p>
                </div>
                <div class="ciq-insight-item" style="border-left-color: {SEMANTIC_COLORS["clusters"]};">
                    <p class="ciq-insight-label">Largest Customer Cluster</p>
                    <p class="ciq-insight-value">{top_cluster["Cluster_Name"]} ({int(top_cluster["Customers"]):,} / {top_cluster_pct:.1f}%)</p>
                </div>
                <div class="ciq-insight-item" style="border-left-color: {SEMANTIC_COLORS["returns"]};">
                    <p class="ciq-insight-label">Return-to-Gross Ratio</p>
                    <p class="ciq-insight-value">{return_rate_pct:.2f}% ({data["return_invoices"]:,} return invoices)</p>
                </div>
                {top_rule_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Secondary Analytics Grid (1:1) -> Customer Segment Summary + Product Association Highlights
    seg_col, assoc_col = st.columns(2)

    with seg_col:
        st.subheader("Customer Segment Summary")
        fig = px.bar(
            clusters_df.sort_values("Customers", ascending=False),
            x="Cluster_Name",
            y="Customers",
            color="Cluster_Name",
            title="Identified Customers by K-Means Cluster",
            color_discrete_sequence=ACCENT_PALETTE,
        )
        style_plotly_fig(fig, height=360)
        st.plotly_chart(fig, use_container_width=True)

    with assoc_col:
        st.subheader("Product Association Highlights")
        if not rules_df.empty:
            top5_rules = (
                rules_df.sort_values(["lift", "confidence"], ascending=[False, False])
                .head(5)[["antecedents_name", "consequents_name", "support", "confidence", "lift"]]
                .rename(
                    columns={
                        "antecedents_name": "Antecedent",
                        "consequents_name": "Consequent",
                        "support": "Support",
                        "confidence": "Confidence",
                        "lift": "Lift",
                    }
                )
            )
            st.dataframe(top5_rules, use_container_width=True, hide_index=True, height=315)
        else:
            st.info("Association rules file not found.")

    st.caption(
        "Source: UCI Online Retail II. Gross sales = Quantity × Price (excluding cancellations and invalid quantities/prices). "
        "Returns are calculated separately and not subtracted from gross sales."
    )
