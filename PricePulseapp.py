import streamlit as st
import pandas as pd
import numpy as np

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="PricePulse | Dynamic Pricing",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# CUSTOM DESIGN
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 0%, rgba(25, 105, 150, .18), transparent 28%),
            linear-gradient(135deg, #071321 0%, #0b1b2b 55%, #10263a 100%);
        color: #edf6ff;
    }

    [data-testid="stHeader"] {
        background: rgba(7, 19, 33, .85);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a1a2a 0%, #102b40 100%);
        border-right: 1px solid rgba(89, 190, 220, .18);
    }

    [data-testid="stSidebar"] * {
        color: #eaf6ff;
    }

    h1, h2, h3, p, label, .stMarkdown {
        color: #edf6ff;
    }

    .hero {
        padding: 28px 30px;
        border-radius: 22px;
        background: linear-gradient(115deg, #102e49 0%, #124d68 58%, #087e8b 100%);
        border: 1px solid rgba(132, 226, 241, .25);
        box-shadow: 0 16px 38px rgba(0, 0, 0, .22);
        margin-bottom: 24px;
    }

    .hero-kicker {
        color: #9eeaf0;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 12px;
        font-weight: 800;
    }

    .hero-title {
        color: #ffffff;
        font-size: 38px;
        line-height: 1.15;
        font-weight: 800;
        margin: 8px 0;
    }

    .hero-subtitle {
        color: #d2edf5;
        font-size: 16px;
        margin: 0;
    }

    .section-heading {
        color: #f3f9ff;
        font-size: 23px;
        font-weight: 750;
        margin: 12px 0 5px 0;
    }

    .section-note {
        color: #a9c1d3;
        font-size: 13px;
        margin-bottom: 15px;
    }

    .kpi-card {
        padding: 20px 21px;
        min-height: 125px;
        border-radius: 17px;
        background: linear-gradient(145deg, rgba(21, 52, 76, .98), rgba(13, 37, 57, .98));
        border: 1px solid rgba(116, 204, 224, .22);
        box-shadow: 0 10px 24px rgba(0, 0, 0, .18);
    }

    .kpi-label {
        color: #a9c8da;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 9px;
    }

    .kpi-value {
        color: #ffffff;
        font-size: 29px;
        font-weight: 800;
        letter-spacing: -.5px;
    }

    .kpi-foot {
        color: #75dce4;
        font-size: 11px;
        margin-top: 5px;
    }

    .panel {
        background: rgba(15, 39, 59, .78);
        border: 1px solid rgba(111, 190, 215, .17);
        border-radius: 17px;
        padding: 18px 20px;
        margin: 10px 0 18px 0;
    }

    .notice {
        background: rgba(20, 111, 132, .18);
        border: 1px solid rgba(91, 214, 224, .30);
        color: #c9f5f5;
        border-radius: 12px;
        padding: 13px 16px;
        font-size: 13px;
        margin: 10px 0 15px 0;
    }

    .warning-note {
        background: rgba(161, 112, 29, .16);
        border: 1px solid rgba(241, 190, 93, .30);
        color: #ffe6ad;
        border-radius: 12px;
        padding: 13px 16px;
        font-size: 13px;
        margin: 12px 0;
    }

    div[data-testid="stMetric"] {
        background: rgba(20, 49, 72, .85);
        border: 1px solid rgba(107, 190, 215, .2);
        border-radius: 14px;
        padding: 14px 16px;
    }

    div[data-testid="stMetric"] label {
        color: #a9c8da !important;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #0d9eae, #18b8c5);
        color: white;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
    }

    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid rgba(118, 190, 213, .20);
        border-radius: 12px;
        overflow: hidden;
    }

    .footer {
        text-align: center;
        color: #8eabba;
        font-size: 12px;
        padding: 22px 0 8px 0;
    }

    hr {
        border-color: rgba(128, 190, 210, .18);
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------
DATA_FILE = "pricepulse_pricing_recommendations.csv"

try:
    df = pd.read_csv(DATA_FILE)
except FileNotFoundError:
    st.error(
        f"Could not find `{DATA_FILE}`. Keep app.py and the CSV file "
        "in the same folder, then run the dashboard again."
    )
    st.stop()

required_columns = [
    "product_id",
    "unit_price",
    "avg_competitor_price",
    "recommended_price",
    "price_difference_percent"
]

missing_columns = [col for col in required_columns if col not in df.columns]
if missing_columns:
    st.error(f"Missing required columns in the CSV: {missing_columns}")
    st.stop()

for col in ["unit_price", "avg_competitor_price", "recommended_price",
            "price_difference_percent"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["product_id", "unit_price", "recommended_price"]).copy()

if df.empty:
    st.error("The pricing CSV has no usable product records.")
    st.stop()

total_products = df["product_id"].nunique()
avg_price = df["unit_price"].mean()
avg_competitor = df["avg_competitor_price"].mean()

df["price_change"] = df["recommended_price"] - df["unit_price"]
df["pricing_action"] = np.where(
    df["price_change"] > 0.01,
    "Increase Price",
    np.where(df["price_change"] < -0.01, "Decrease Price", "Maintain Price")
)

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 💰 PricePulse")
    st.caption("Dynamic Pricing & Revenue Intelligence")
    st.markdown("---")
    st.markdown("### Dashboard Sections")
    st.caption("Overview • Pricing Analysis • Revenue Simulation")
    st.markdown("---")
    st.markdown("### Dataset Snapshot")
    st.metric("Products", f"{total_products}")
    st.metric("Records", f"{len(df):,}")
    st.caption("Data-driven pricing insights")
    st.markdown("---")
    st.caption("Glowlogics | AI Internship Project")

# ---------------------------------------------------------
# HERO HEADER
# ---------------------------------------------------------
st.markdown("""
<div class="hero">
    <div class="hero-kicker">AI-Powered Pricing Intelligence</div>
    <div class="hero-title">💰 PricePulse</div>
    <p class="hero-subtitle">Adaptive Dynamic Pricing &amp; Revenue Optimization Engine</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------
k1, k2, k3 = st.columns(3)
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📦 TOTAL PRODUCTS</div>
        <div class="kpi-value">{total_products:,}</div>
        <div class="kpi-foot">Unique products analyzed</div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🏷️ AVERAGE CURRENT PRICE</div>
        <div class="kpi-value">{avg_price:,.2f}</div>
        <div class="kpi-foot">Average selling price</div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🛒 AVERAGE COMPETITOR PRICE</div>
        <div class="kpi-value">{avg_competitor:,.2f}</div>
        <div class="kpi-foot">Average competitor benchmark</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------------------------------------------------
# PRODUCT FILTER
# ---------------------------------------------------------
st.markdown('<div class="section-heading">🔎 Product-wise Pricing Analysis</div>',
            unsafe_allow_html=True)
st.markdown('<div class="section-note">Explore current, competitor and recommended prices for each product.</div>',
            unsafe_allow_html=True)

selected_product = st.selectbox(
    "Select Product",
    ["All Products"] + sorted(df["product_id"].astype(str).unique().tolist())
)

if selected_product != "All Products":
    view_df = df[df["product_id"].astype(str) == selected_product].copy()
else:
    view_df = df.copy()

display_columns = [
    "product_id", "unit_price", "avg_competitor_price",
    "recommended_price", "price_difference_percent"
]
st.dataframe(
    view_df[display_columns].round(2),
    use_container_width=True,
    hide_index=True
)

# ---------------------------------------------------------
# PRICING CHARTS
# ---------------------------------------------------------
st.markdown('<div class="section-heading">📊 Pricing Comparison</div>',
            unsafe_allow_html=True)
st.markdown('<div class="section-note">Compare current prices with recommendations and competitor benchmarks.</div>',
            unsafe_allow_html=True)

chart_left, chart_right = st.columns(2)

with chart_left:
    st.markdown("#### Current vs Recommended Price")
    current_recommended = view_df.set_index("product_id")[
        ["unit_price", "recommended_price"]
    ]
    st.bar_chart(current_recommended, color=["#28b8d0", "#7b70ed"])

with chart_right:
    st.markdown("#### Current vs Competitor Price")
    competitor_chart = view_df.set_index("product_id")[
        ["unit_price", "avg_competitor_price"]
    ]
    st.bar_chart(competitor_chart, color=["#28b8d0", "#f3a64a"])

# ---------------------------------------------------------
# PRICING ACTION SUMMARY
# ---------------------------------------------------------
st.markdown('<div class="section-heading">⚡ Pricing Action Summary</div>',
            unsafe_allow_html=True)
st.markdown('<div class="section-note">Number of products assigned to each pricing action.</div>',
            unsafe_allow_html=True)

action_order = ["Increase Price", "Decrease Price", "Maintain Price"]
action_counts = (
    df["pricing_action"].value_counts()
    .reindex(action_order, fill_value=0)
)
a1, a2, a3 = st.columns(3)
action_colors = ["#28b8d0", "#f16f79", "#8b83ed"]
for col, action, color in zip([a1, a2, a3], action_order, action_colors):
    with col:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{action.upper()}</div>
            <div class="kpi-value" style="color:{color}">{int(action_counts[action])}</div>
            <div class="kpi-foot">Products</div>
        </div>
        """, unsafe_allow_html=True)

action_chart = action_counts.rename_axis("Pricing Action").to_frame("Products")
st.bar_chart(action_chart, color="#8b83ed")

# ---------------------------------------------------------
# REVENUE SIMULATION
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-heading">💸 Revenue Simulation</div>',
            unsafe_allow_html=True)
st.markdown('<div class="section-note">Experiment with selling prices and estimate their impact on demand and revenue.</div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="notice">
    This is a hypothetical simulation based on price elasticity.
    It does not represent guaranteed real-world revenue.
</div>
""", unsafe_allow_html=True)

if "qty" in view_df.columns:
    default_demand = 100
    st.caption("Historical quantity data detected. The simulation will use the available qty values.")
else:
    st.caption("Historical quantity column is unavailable. An illustrative baseline demand will be used.")
    default_demand = st.number_input(
        "Assumed baseline demand (units per product)",
        min_value=1,
        value=100,
        step=10
    )

sim_left, sim_right = st.columns(2)
with sim_left:
    price_change_percent = st.slider(
        "Adjust Selling Price (%)",
        min_value=-30,
        max_value=30,
        value=0,
        step=1
    )
with sim_right:
    elasticity = st.slider(
        "Assumed Price Elasticity of Demand",
        min_value=-3.0,
        max_value=0.0,
        value=-1.0,
        step=0.1
    )

sim_df = view_df.copy()

if "qty" in sim_df.columns:
    sim_df["baseline_demand"] = pd.to_numeric(
        sim_df["qty"], errors="coerce"
    ).fillna(default_demand).clip(lower=0)
else:
    sim_df["baseline_demand"] = default_demand

sim_df["simulated_price"] = (
    sim_df["unit_price"] * (1 + price_change_percent / 100)
)

price_ratio = np.where(
    sim_df["unit_price"] > 0,
    sim_df["simulated_price"] / sim_df["unit_price"].replace(0, 1),
    1
)

sim_df["simulated_demand"] = (
    sim_df["baseline_demand"] * np.power(price_ratio, elasticity)
)
sim_df["current_revenue"] = sim_df["unit_price"] * sim_df["baseline_demand"]
sim_df["simulated_revenue"] = (
    sim_df["simulated_price"] * sim_df["simulated_demand"]
)

total_current_revenue = sim_df["current_revenue"].sum()
total_simulated_revenue = sim_df["simulated_revenue"].sum()
revenue_difference = total_simulated_revenue - total_current_revenue

if total_current_revenue != 0:
    revenue_change_percent = (revenue_difference / total_current_revenue) * 100
else:
    revenue_change_percent = 0

r1, r2, r3 = st.columns(3)
r1.metric("Current Revenue", f"{total_current_revenue:,.2f}")
r2.metric("Simulated Revenue", f"{total_simulated_revenue:,.2f}")
r3.metric(
    "Revenue Change",
    f"{revenue_change_percent:+.2f}%",
    delta=f"{revenue_difference:,.2f}"
)

revenue_chart = pd.DataFrame({
    "Current Revenue": [total_current_revenue],
    "Simulated Revenue": [total_simulated_revenue]
}, index=["Revenue"])
st.markdown("#### Current Revenue vs Simulated Revenue")
st.bar_chart(revenue_chart, color=["#28b8d0", "#8b83ed"])

st.markdown("#### Product-wise Simulation Details")
simulation_columns = [
    "product_id", "unit_price", "simulated_price", "baseline_demand",
    "simulated_demand", "current_revenue", "simulated_revenue"
]
st.dataframe(
    sim_df[simulation_columns].round(2),
    use_container_width=True,
    hide_index=True
)
st.caption(
    "Demand is estimated using the constant-elasticity formula. "
    "Actual market demand may differ."
)

# ---------------------------------------------------------
# PROJECT INFORMATION & DISCLAIMER
# ---------------------------------------------------------
st.markdown("---")
st.markdown('<div class="section-heading">📘 Project Information</div>',
            unsafe_allow_html=True)

info1, info2 = st.columns(2)
with info1:
    st.markdown("""
    <div class="panel">
        <b>Core Capabilities</b><br><br>
        • Demand forecasting using Random Forest Regression<br>
        • Historical price elasticity analysis<br>
        • Competitor price comparison
    </div>
    """, unsafe_allow_html=True)
with info2:
    st.markdown("""
    <div class="panel">
        <b>Pricing Intelligence</b><br><br>
        • Bounded pricing recommendations<br>
        • Product-level pricing actions<br>
        • Interactive hypothetical revenue simulation
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="warning-note">
    Recommendations and revenue estimates are model-based illustrations,
    not validated real-world outcomes.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    PricePulse • Adaptive Dynamic Pricing &amp; Revenue Optimization Engine<br>
    Glowlogics | AI Internship Project
</div>
""", unsafe_allow_html=True)

st.success("PricePulse Dashboard Loaded Successfully!")
