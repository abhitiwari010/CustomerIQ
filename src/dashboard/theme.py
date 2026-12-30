import streamlit as st

ACCENT_PALETTE = [
    "#3B82F6",  # Electric Blue (Revenue / Primary)
    "#6366F1",  # Indigo (Segments)
    "#8B5CF6",  # Violet (Clusters)
    "#06B6D4",  # Cyan (Secondary)
    "#10B981",  # Emerald (Association / Lift)
    "#F59E0B",  # Amber (Returns / Caution)
    "#EC4899",  # Pink
    "#94A3B8",  # Slate
]

SEMANTIC_COLORS = {
    "revenue": "#3B82F6",
    "segments": "#6366F1",
    "clusters": "#8B5CF6",
    "returns": "#F59E0B",
    "association": "#10B981",
}


def apply_global_styles() -> None:
    """Inject cohesive dark SaaS analytics CSS across all CustomerIQ pages."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
            max-width: 1440px;
        }
        html, body, [class*="css"] {
            font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        /* Hero Header */
        .ciq-hero {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1.1rem 1.4rem;
            margin-bottom: 1.2rem;
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.11), rgba(139, 92, 246, 0.09));
            border: 1px solid rgba(99, 102, 241, 0.25);
            border-radius: 14px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.28);
        }
        .ciq-title {
            font-size: 1.8rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            background: linear-gradient(90deg, #F8FAFC 0%, #93C5FD 55%, #C4B5FD 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
            line-height: 1.2;
        }
        .ciq-subtitle {
            color: #94A3B8;
            font-size: 0.9rem;
            margin: 0.2rem 0 0 0;
        }
        .ciq-badge {
            font-size: 0.74rem;
            font-weight: 600;
            color: #C7D2FE;
            background: rgba(99, 102, 241, 0.16);
            border: 1px solid rgba(99, 102, 241, 0.35);
            padding: 0.3rem 0.75rem;
            border-radius: 999px;
            white-space: nowrap;
        }

        /* Section Headers */
        .ciq-section-header {
            margin: 0.2rem 0 1rem 0;
            padding-bottom: 0.55rem;
            border-bottom: 1px solid rgba(148, 163, 184, 0.16);
        }
        .ciq-section-title {
            font-size: 1.32rem;
            font-weight: 700;
            color: #F8FAFC;
            margin: 0;
            letter-spacing: -0.01em;
        }
        .ciq-section-desc {
            font-size: 0.88rem;
            color: #94A3B8;
            margin: 0.2rem 0 0 0;
        }

        /* KPI Metric Cards */
        div[data-testid="stMetric"] {
            min-height: 118px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            background: linear-gradient(180deg, #111827 0%, #0F172A 100%);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 12px;
            padding: 1rem 1.15rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
            transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
        }
        div[data-testid="stMetric"]:hover {
            transform: translateY(-2px);
            border-color: rgba(99, 102, 241, 0.55);
            box-shadow: 0 8px 22px rgba(59, 130, 246, 0.14);
        }
        div[data-testid="stMetricLabel"] {
            color: #94A3B8;
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        div[data-testid="stMetricValue"] {
            color: #F8FAFC;
            font-size: 1.6rem;
            font-weight: 700;
        }

        /* Business Insights Panel */
        .ciq-insight-panel {
            background: linear-gradient(180deg, #111827 0%, #0D1424 100%);
            border: 1px solid rgba(99, 102, 241, 0.26);
            border-radius: 12px;
            padding: 1.1rem 1.2rem;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
        }
        .ciq-insight-title {
            font-size: 0.95rem;
            font-weight: 700;
            color: #E2E8F0;
            margin: 0 0 0.75rem 0;
            letter-spacing: 0.01em;
        }
        .ciq-insight-item {
            padding: 0.55rem 0.7rem;
            margin-bottom: 0.55rem;
            background: rgba(15, 23, 42, 0.75);
            border-left: 3px solid #6366F1;
            border-radius: 6px;
        }
        .ciq-insight-item:last-child {
            margin-bottom: 0;
        }
        .ciq-insight-label {
            font-size: 0.74rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #94A3B8;
            margin: 0;
        }
        .ciq-insight-value {
            font-size: 0.92rem;
            font-weight: 600;
            color: #F8FAFC;
            margin: 0.15rem 0 0 0;
        }

        /* Sidebar Navigation */
        section[data-testid="stSidebar"] {
            width: 245px !important;
            min-width: 245px !important;
            background-color: #0D121F;
            border-right: 1px solid rgba(148, 163, 184, 0.14);
        }
        .ciq-nav-group {
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            color: #64748B;
            margin: 0.85rem 0 0.35rem 0.2rem;
        }
        section[data-testid="stSidebar"] div[role="radiogroup"] > label {
            border-radius: 8px;
            padding: 0.45rem 0.7rem;
            margin-bottom: 0.18rem;
            border: 1px solid transparent;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }
        section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background-color: rgba(99, 102, 241, 0.12);
            border-color: rgba(99, 102, 241, 0.28);
        }
        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
            background: linear-gradient(90deg, rgba(59, 130, 246, 0.22), rgba(139, 92, 246, 0.18));
            border-color: rgba(99, 102, 241, 0.6);
            font-weight: 600;
        }

        /* Buttons & DataFrames */
        .stButton > button, .stDownloadButton > button {
            background: linear-gradient(135deg, #3B82F6 0%, #6366F1 100%);
            color: #FFFFFF;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.5rem 1rem;
            transition: opacity 0.15s ease, transform 0.15s ease;
        }
        .stButton > button:hover, .stDownloadButton > button:hover {
            opacity: 0.92;
            transform: translateY(-1px);
        }
        div[data-testid="stDataFrame"] {
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 10px;
            overflow: hidden;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(title: str, description: str = "") -> None:
    """Render a consistent section header with optional subtitle."""
    desc_html = f'<p class="ciq-section-desc">{description}</p>' if description else ""
    st.markdown(
        f"""
        <div class="ciq-section-header">
            <h2 class="ciq-section-title">{title}</h2>
            {desc_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly_fig(fig, height: int = 380):
    """Apply consistent dark SaaS styling to any Plotly figure."""
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(17, 24, 39, 0.65)",
        plot_bgcolor="rgba(11, 15, 25, 0.45)",
        font=dict(
            family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif",
            color="#E2E8F0",
            size=12,
        ),
        title_font=dict(size=15, color="#F8FAFC"),
        margin=dict(l=28, r=24, t=52, b=36),
        colorway=ACCENT_PALETTE,
        legend=dict(
            bgcolor="rgba(15, 23, 42, 0.6)",
            bordercolor="rgba(148, 163, 184, 0.2)",
            borderwidth=1,
        ),
    )
    fig.update_xaxes(
        automargin=True,
        gridcolor="rgba(148, 163, 184, 0.12)",
        zerolinecolor="rgba(148, 163, 184, 0.2)",
    )
    fig.update_yaxes(
        automargin=True,
        gridcolor="rgba(148, 163, 184, 0.12)",
        zerolinecolor="rgba(148, 163, 184, 0.2)",
    )
    return fig
