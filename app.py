import streamlit as st

from src.dashboard.theme import apply_global_styles

st.set_page_config(
    page_title="CustomerIQ | Customer Intelligence",
    page_icon="assets/customeriq_icon.svg",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_global_styles()

# ---------------- PERSISTENT NAVIGATION RAIL ----------------

st.sidebar.image("assets/customeriq_logo.svg", width=205)
st.sidebar.markdown(
    '<div style="font-size: 0.78rem; color: #94A3B8; margin: -0.35rem 0 0.75rem 0;">Customer Behavior &amp; Intelligence</div>',
    unsafe_allow_html=True,
)

NAV_GROUPS = {
    "Core Intelligence": [
        "Executive Overview",
        "Sales & Returns",
    ],
    "Customer Segmentation": [
        "RFM Customer Intelligence",
        "K-Means Segmentation",
    ],
    "Product & Predictive": [
        "Market Basket Analysis",
        "Purchase Prediction",
    ],
}

all_pages = [p for group in NAV_GROUPS.values() for p in group]

st.sidebar.markdown('<div class="ciq-nav-group">Navigation</div>', unsafe_allow_html=True)
selected_page = st.sidebar.radio(
    "NAVIGATION",
    all_pages,
    label_visibility="collapsed",
)

st.sidebar.divider()
st.sidebar.caption("Dataset: UCI Online Retail II")
st.sidebar.caption("CustomerIQ | BITS Pilani")

# ---------------- MAIN HEADER ----------------

st.markdown(
    """
    <div class="ciq-hero">
        <div>
            <p class="ciq-title">CustomerIQ</p>
            <p class="ciq-subtitle">AI-Powered Customer Behavior Analysis &amp; Intelligence Platform</p>
        </div>
        <div class="ciq-badge">Analytics Suite</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------- PAGE ROUTING ----------------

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
