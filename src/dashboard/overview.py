from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/processed")


@st.cache_data
def load_overview_data():
    sales = pd.read_csv(
        DATA / "cleaned_sales.csv",
        usecols=["Invoice", "Quantity", "Price", "InvoiceDate", "Customer ID"],
        parse_dates=["InvoiceDate"],
    )

    returns = pd.read_csv(
        DATA / "returns.csv",
        usecols=["Invoice", "Quantity", "Price"],
    )

    clusters = pd.read_csv(
        DATA / "kmeans_customer_segments.csv",
        usecols=["Cluster_Name"],
    )

    sales["Revenue"] = sales["Quantity"] * sales["Price"]
    sales["Month"] = sales["InvoiceDate"].dt.to_period("M").astype(str)

    monthly_sales = sales.groupby("Month", as_index=False)["Revenue"].sum()

    return {
        "revenue": sales["Revenue"].sum(),
        "invoices": sales["Invoice"].nunique(),
        "customers": sales["Customer ID"].nunique(),
        "return_value": (returns["Quantity"].abs() * returns["Price"]).sum(),
        "return_invoices": returns["Invoice"].nunique(),
        "monthly_sales": monthly_sales,
        "clusters": clusters["Cluster_Name"].value_counts().reset_index(),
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

    cluster_data = data["clusters"]
    cluster_data.columns = ["Customer Segment", "Customers"]

    fig = px.bar(
        cluster_data,
        x="Customer Segment",
        y="Customers",
        color="Customer Segment",
        title="Customers by K-Means Segment",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Source: UCI Online Retail II. Gross sales = Quantity × Price. "
        "Returns are calculated separately. Purchase prediction uses "
        "a separate dataset."
    )
