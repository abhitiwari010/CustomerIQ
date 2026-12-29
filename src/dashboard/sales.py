from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path("data/processed")


@st.cache_data
def load_sales_data():
    sales = pd.read_csv(
        DATA / "cleaned_sales.csv",
        usecols=[
            "Invoice",
            "StockCode",
            "Description",
            "Quantity",
            "Price",
            "InvoiceDate",
            "Country",
        ],
        parse_dates=["InvoiceDate"],
    )

    returns = pd.read_csv(
        DATA / "returns.csv",
        usecols=[
            "Invoice",
            "StockCode",
            "Description",
            "Quantity",
            "Price",
            "InvoiceDate",
            "Country",
        ],
        parse_dates=["InvoiceDate"],
    )

    sales["Revenue"] = sales["Quantity"] * sales["Price"]
    returns["ReturnValue"] = (
        returns["Quantity"].abs() * returns["Price"]
    )

    monthly_sales = (
        sales.assign(Month=sales["InvoiceDate"].dt.to_period("M").astype(str))
        .groupby("Month", as_index=False)["Revenue"]
        .sum()
    )

    monthly_returns = (
        returns.assign(Month=returns["InvoiceDate"].dt.to_period("M").astype(str))
        .groupby("Month", as_index=False)["ReturnValue"]
        .sum()
    )

    top_products = (
        sales.groupby("Description", as_index=False)
        .agg(Revenue=("Revenue", "sum"), Quantity=("Quantity", "sum"))
        .sort_values("Revenue", ascending=False)
        .head(10)
    )

    country_sales = (
        sales.groupby("Country", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )

    return {
        "sales": sales,
        "returns": returns,
        "monthly_sales": monthly_sales,
        "monthly_returns": monthly_returns,
        "top_products": top_products,
        "country_sales": country_sales,
    }


def show_sales():
    st.title("Sales & Returns")
    st.caption("Detailed historical sales performance and return analysis")

    with st.spinner("Loading sales and returns data..."):
        data = load_sales_data()

    sales = data["sales"]
    returns = data["returns"]

    total_sales = sales["Revenue"].sum()
    total_returns = returns["ReturnValue"].sum()
    invoice_count = sales["Invoice"].nunique()
    return_count = returns["Invoice"].nunique()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Gross Sales", f"{total_sales:,.2f}")
    c2.metric("Sales Invoices", f"{invoice_count:,}")
    c3.metric("Return Value", f"{total_returns:,.2f}")
    c4.metric("Return Invoices", f"{return_count:,}")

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
