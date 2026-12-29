# CustomerIQ – Customer Behavior Analysis & Intelligence Platform

CustomerIQ is a data analytics and machine learning project designed to help businesses understand customer behavior, analyze sales performance, identify customer segments, discover product associations, and explore purchase predictions.

The project combines historical e-commerce transaction analysis with a separate customer purchase prediction model in one interactive Streamlit dashboard.

## Features

CustomerIQ includes six interactive modules:

### 1. Executive Overview
- Overall sales performance.
- Total transactions and identified customers.
- Return statistics.
- Monthly sales trends.
- Customer cluster distribution.

### 2. Sales & Returns Analysis
- Monthly sales analysis.
- Monthly return trends.
- Top-selling products.
- Country-wise sales performance.
- Separate analysis of sales and returns.

### 3. RFM Customer Intelligence
- Recency, Frequency, and Monetary analysis.
- Customer segmentation using RFM scores.
- Customer segment distribution.
- Customer-level exploration.
- Business recommendations for different segments.

### 4. K-Means Customer Segmentation
- Unsupervised customer segmentation.
- Five customer clusters.
- Cluster distribution and profiling.
- Comparison of customer purchasing behavior.
- Customer-level cluster exploration.

### 5. Market Basket Analysis
- Frequent itemset mining.
- Association rule generation.
- Support, confidence, and lift analysis.
- Identification of frequently purchased product combinations.

### 6. Purchase Prediction
- Machine learning-based purchase classification.
- Random Forest model.
- Interactive customer input form.
- Prediction probabilities for both output classes.

**Note:** The purchase prediction module uses a separate dataset from the historical transaction analysis. The two datasets are not merged.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- MLxtend
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Datasets

### 1. UCI Online Retail II

Source: UCI Machine Learning Repository – Online Retail II.

This dataset contains historical online retail transactions from a UK-based online retailer.

It is used for:
- Exploratory Data Analysis.
- Sales and returns analysis.
- RFM customer analysis.
- K-Means customer segmentation.
- Market Basket Analysis.

The original Excel workbook is not included in this repository.

Download the dataset and place it at:

`data/raw/online_retail_II.xlsx`

The cleaning script combines both worksheets and generates:

- `data/processed/cleaned_sales.csv`
- `data/processed/returns.csv`

### 2. Customer Purchase Prediction Dataset

A separate customer purchase behavior dataset is used for the purchase prediction module.

It contains customer attributes such as:
- Age
- Gender
- Annual Income
- Number of Purchases
- Product Category
- Time Spent on Website
- Loyalty Program
- Discounts Availed

The target variable is `PurchaseStatus`.

The processed dataset and trained model are included in the repository.

## Project Structure

```text
CustomerIQ/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   └── online_retail_II.xlsx
│   │
│   └── processed/
│       ├── returns.csv
│       ├── rfm_customers.csv
│       ├── kmeans_customer_segments.csv
│       ├── frequent_itemsets_v2.csv
│       ├── association_rules_v2.csv
│       └── customer_purchase_dedup.csv
│
├── models/
│   └── purchase_model.joblib
│
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_rfm_customer_analysis.ipynb
│   ├── 03_kmeans_customer_segmentation.ipynb
│   ├── 04_market_basket_analysis.ipynb
│   └── 04_market_basket_analysis_v2.ipynb
│
└── src/
    ├── clean_data.py
    └── dashboard/
        ├── overview.py
        ├── sales.py
        ├── rfm.py
        ├── kmeans.py
        ├── market_basket.py
        └── purchase_prediction.py

## Contributors

- **Abhishek Tiwari** – Data cleaning, exploratory data analysis, RFM analysis, K-Means clustering, Market Basket Analysis, and dashboard integration.
- **Nanditha** – Customer purchase prediction model and related analysis.
