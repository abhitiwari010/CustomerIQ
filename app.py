import streamlit as st

st.set_page_config(
    page_title="CustomerIQ | Customer Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- PAGE CONFIGURATION ----------------

st.markdown("""
<style>
    .main-header {
        font-size: 2.3rem;
        font-weight: 800;
        color: #4F46E5;
        margin-bottom: 0;
    }
    .sub-header {
        color: #64748b;
        font-size: 1rem;
        margin-top: 0.3rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("📊 CustomerIQ")
st.sidebar.caption("Customer Behavior Analysis & Intelligence")

pages = [
    "Executive Overview",
    "Sales & Returns",
    "RFM Customer Intelligence",
    "K-Means Segmentation",
    "Market Basket Analysis",
    "Purchase Prediction"
]

selected_page = st.sidebar.radio(
    "NAVIGATION",
    pages
)

st.sidebar.divider()
st.sidebar.caption("CustomerIQ | BITS Pilani")

# ---------------- MAIN CONTENT ----------------

st.markdown(
    '<p class="main-header">CustomerIQ</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-header">Customer Behavior Analysis & Intelligence Platform</p>',
    unsafe_allow_html=True
)

st.divider()

if selected_page == "Executive Overview":
    from src.dashboard.overview import show_overview
    show_overview()

elif selected_page == "Sales & Returns":
    from src.dashboard.sales import show_sales
    show_sales()

elif selected_page == "RFM Customer Intelligence":
    from src.dashboard.rfm import show_rfm
    show_rfm()

elif selected_page == "K-Means Segmentation":
    from src.dashboard.kmeans import show_kmeans
    show_kmeans()

elif selected_page == "Market Basket Analysis":
    from src.dashboard.market_basket import show_market_basket
    show_market_basket()

elif selected_page == "Purchase Prediction":
    from src.dashboard.purchase_prediction import show_purchase_prediction
    show_purchase_prediction()

st.divider()
st.caption("CustomerIQ | Data-driven Customer Intelligence")
