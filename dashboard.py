import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Whirlpool Sell-Out Dashboard", layout="wide")

# ==========================================
# CUSTOM CSS FOR PROFESSIONAL LOOK
# ==========================================
st.markdown("""
<style>
body {
    background-color: #F7F9FC;
}
.sidebar .sidebar-content {
    background-color: #eef2f7;
}
.metric-card {
    background-color: white;
    padding: 18px 20px;
    border-radius: 12px;
    box-shadow: 0px 1px 3px rgba(0,0,0,0.08);
    text-align: left;
}
.kpi-title {
    color: #6c757d;
    font-size: 13px;
    letter-spacing: 1px;
    margin-bottom: -2px;
}
.kpi-value {
    font-size: 26px;
    font-weight: 700;
}
.kpi-change-pos {
    font-size: 13px;
    color: #1DB954;
}
.kpi-change-neg {
    font-size: 13px;
    color: #E03131;
}
.section-title {
    font-size: 18px;
    font-weight: 600;
    margin-top: 18px;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR – FILTERS (DUMMY OPTIONS)
# ==========================================
st.sidebar.header("Filters")

selected_tp = st.sidebar.selectbox(
    "Trading Partner",
    ["All Partners", "Liverpool", "Chedraui", "Sears", "Walmart"]
)

selected_category = st.sidebar.selectbox(
    "Product Category",
    ["All Categories", "Refrigerators", "Washers", "Dryers", "Ovens"]
)

selected_month = st.sidebar.selectbox(
    "Reference Month",
    ["Full Year 2022", "Jan 2022", "Feb 2022", "Mar 2022", "Apr 2022"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Dummy prototype based on SellOut dataset structure.")

# ==========================================
# HEADER
# ==========================================
col_title, col_date = st.columns([3, 1.5])

with col_title:
    st.markdown("## **Sell-Out Overview Dashboard**")
    st.markdown("Welcome, **<Full Name>**!")

with col_date:
    st.date_input("Date range", [])

st.markdown(
    f"*Current view: **{selected_tp}** – **{selected_category}** – **{selected_month}***"
)

st.markdown("---")

# ==========================================
# TOP KPI CARDS (DUMMY VALUES AS IF FROM SELLOUT)
# ==========================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-title'>TOTAL SELLOUT UNITS</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-value'>48,920</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-change-pos'>▲ 9.6% vs PY</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-title'>NET REVENUE</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-value'>$732.8K</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-change-pos'>▲ 6.3% vs PY</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-title'>AVERAGE DISCOUNT</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-value'>13.7%</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-change-neg'>▼ 0.8 pts vs PY</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col4:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-title'>ACTIVE SKUs</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-value'>184</div>", unsafe_allow_html=True)
    st.markdown("<div class='kpi-change-pos'>▲ 5 new vs PY</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# TABS – LIKE Sales / Profit / Orders, BUT FOR SELLOUT
# ==========================================
tab1, tab2, tab3 = st.tabs(["📈 Sell-Out", "💰 Revenue & Margin", "🤖 ML Predictions"])

# ==========================================
# TAB 1 – SELLOUT
# ==========================================
with tab1:
    # dummy monthly sellout as if aggregated from SellOut
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
    sellout_units = [4800, 5200, 5100, 5300, 5600, 5900, 6100, 5920]

    st.markdown("<div class='section-title'>Sell-Out Trend (Units)</div>",
                unsafe_allow_html=True)
    st.line_chart(pd.DataFrame({"Sell-Out Units": sellout_units}, index=months))

    colA, colB = st.columns(2)

    with colA:
        st.markdown("<div class='section-title'>Sell-Out by Trading Partner</div>",
                    unsafe_allow_html=True)
        tp_data = pd.DataFrame(
            {
                "Liverpool": [14200],
                "Chedraui": [9800],
                "Sears": [7600],
                "Walmart": [12100],
                "Other": [8180],
            }
        )
        st.bar_chart(tp_data)

    with colB:
        st.markdown("<div class='section-title'>Sell-Out by Category</div>",
                    unsafe_allow_html=True)
        cat_data = pd.DataFrame(
            {
                "Refrigerators": [15800],
                "Washers": [13200],
                "Dryers": [8400],
                "Ovens": [6900],
                "Other": [6520],
            }
        )
        st.bar_chart(cat_data)

    colC, colD = st.columns(2)

    with colC:
        st.markdown("<div class='section-title'>Top 10 SKUs (Units)</div>",
                    unsafe_allow_html=True)
        top_skus = pd.DataFrame(
            {
                "SKU-REF-01": [3100],
                "SKU-REF-02": [2800],
                "SKU-WASH-03": [2600],
                "SKU-WASH-04": [2400],
                "SKU-DRY-01": [2150],
            }
        )
        st.bar_chart(top_skus)

    with colD:
        st.markdown("<div class='section-title'>Average Discount by Partner</div>",
                    unsafe_allow_html=True)
        disc_data = pd.DataFrame(
            {
                "Liverpool": [11.5],
                "Chedraui": [15.2],
                "Sears": [13.9],
                "Walmart": [12.4],
                "Other": [14.1],
            }
        )
        st.bar_chart(disc_data)

# ==========================================
# TAB 2 – REVENUE & MARGIN
# ==========================================
with tab2:
    st.markdown("<div class='section-title'>Revenue by Category</div>",
                unsafe_allow_html=True)
    rev_cat = pd.DataFrame(
        {
            "Refrigerators": [320_000],
            "Washers": [210_000],
            "Dryers": [110_000],
            "Ovens": [75_000],
            "Other": [17_800],
        }
    )
    st.bar_chart(rev_cat)

    colE, colF = st.columns(2)

    with colE:
        st.markdown("<div class='section-title'>Revenue by Trading Partner</div>",
                    unsafe_allow_html=True)
        rev_tp = pd.DataFrame(
            {
                "Liverpool": [225_000],
                "Chedraui": [160_000],
                "Sears": [120_000],
                "Walmart": [170_000],
                "Other": [57_800],
            }
        )
        st.bar_chart(rev_tp)

    with colF:
        st.markdown("<div class='section-title'>Estimated Gross Margin % by Category</div>",
                    unsafe_allow_html=True)
        margin_cat = pd.DataFrame(
            {
                "Refrigerators": [18.5],
                "Washers": [20.3],
                "Dryers": [19.1],
                "Ovens": [22.4],
                "Other": [16.8],
            }
        )
        st.bar_chart(margin_cat)

# ==========================================
# TAB 3 – ML PREDICTIONS (DUMMY, AS IF TRAINED ON SELLOUT)
# ==========================================
with tab3:
    st.markdown("<div class='section-title'>ML Prediction Summary</div>",
                unsafe_allow_html=True)

    colM1, colM2, colM3 = st.columns(3)

    with colM1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-title'>PREDICTED NEXT-MONTH SELLOUT</div>",
                    unsafe_allow_html=True)
        st.markdown("<div class='kpi-value'>6,120 units</div>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-change-pos'>Scenario: current price & discounts</div>",
                    unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with colM2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-title'>RECOMMENDED PRICE CHANGE</div>",
                    unsafe_allow_html=True)
        st.markdown("<div class='kpi-value'>-2.5%</div>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-change-pos'>Drives +8–10% extra volume</div>",
                    unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with colM3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-title'>MODEL PERFORMANCE (R²)</div>",
                    unsafe_allow_html=True)
        st.markdown("<div class='kpi-value'>0.79</div>", unsafe_allow_html=True)
        st.markdown("<div class='kpi-change-pos'>MAPE ≈ 11.8%</div>",
                    unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Revenue vs Price Scenario (Dummy)</div>",
                unsafe_allow_html=True)

    # dummy curve: price index vs revenue index
    price_points = ["-5%", "-2.5%", "0%", "+2.5%", "+5%"]
    revenue_index = [1.02, 1.05, 1.00, 0.96, 0.91]
    st.line_chart(pd.DataFrame({"Revenue Index": revenue_index}, index=price_points))

    st.markdown("""
**Interpretation (dummy explanation):**  
These results assume the model was trained on historical SellOut data combined with pricing,
discounts and seasonality. The suggested **-2.5% price adjustment** is projected to maximize
revenue while keeping margin within an acceptable band.  
Use this as **decision support**, not an automatic rule: verify against partner strategy,
inventory constraints and upcoming campaigns.
""")

# ==========================================================
# WRITTEN EXPLANATION SECTION (REQUIREMENT OF THE ASSIGNMENT)
# ==========================================================

st.markdown("---")
st.markdown("## 📘 Dashboard Narrative & Explanation")
st.write("Below is the written narrative required by the assignment, integrated into the dashboard for clarity.")

with st.expander("### 1. Problem Context"):
    st.markdown("""
Whirlpool operates across multiple trading partners and product categories, making it difficult 
to track sales performance, pricing behavior, discount strategies, and SKU-level demand in a 
single place. Although the SellOut dataset provides rich historical information about monthly 
units sold, prices, discounts, and trading partners, users often struggle to interpret all 
this information quickly.

This dashboard is designed to solve that problem by integrating **visual analytics, KPIs, and 
machine learning predictions** to support commercial decision-making.
""")

with st.expander("### 2. User Persona"):
    st.markdown("""
**Name:** Ana Torres  
**Role:** Whirlpool Sales & Pricing Analyst  
**Responsibility:** Optimize pricing and sell-out performance for key trading partners.  
**Pain Points:**  
- Difficult to manually combine sell-out, discounts, and pricing trends.  
- Hard to compare trading partners without a unified view.  
- Needs ML-driven insights but must also validate them with business intuition.

**Impact of Data-Driven Decisions:**  
Better pricing decisions can increase volume, grow revenue, reduce overstock, and help negotiation 
with retailers.
""")

with st.expander("### 3. Dashboard Walkthrough"):
    st.markdown("""
**Step 1 – The user begins with the filters on the left**  
They select the Trading Partner, Category, and Month. This updates the view context.

**Step 2 – KPI Cards**  
The user immediately sees:  
- **Total Sell-Out Units**  
- **Net Revenue**  
- **Average Discount**  
- **Active SKUs**

These KPIs quickly summarize performance relative to the previous year.

**Step 3 – Navigate to the tabs**  
- **Sell-Out Tab:** Shows historical trends and distribution across partners, categories, and SKUs.  
- **Revenue & Margin Tab:** Provides financial context needed for price decisions.  
- **ML Predictions Tab:** Shows predicted future sell-out, optimal pricing suggestions, and revenue scenarios.

The flow goes from context → detail → prediction → decision support.
""")

with st.expander("### 4. Machine Learning Results & Limitations"):
    st.markdown("""
The ML section provides three key outputs:

- **Predicted next-month sell-out:** Helps estimate expected demand.  
- **Recommended price change:** Suggests the optimal price adjustment based on historical patterns.  
- **Model performance (R² & MAPE):** Helps the user understand how reliable the model is.

**Important Limitations:**  
- ML predictions are based on historical SellOut behavior, which may not reflect new promotions.  
- New SKUs or SKUs with limited history may produce less accurate estimates.  
- Extreme price changes may fall outside the model's training data.  

Users are encouraged to treat ML results as **decision support, not absolute truth**.
""")

with st.expander("### 5. Sample Use Case (How the Dashboard Is Used)"):
    st.markdown("""
**Scenario:** Ana selects:
- Trading Partner: *Liverpool*  
- Category: *Refrigerators*  
- Month: *January 2022*

**What she sees:**
- Sell-Out trend shows an upward pattern.
- Liverpool is contributing ~14,200 units.
- Average discounts have decreased vs last year.
- Top SKUs show strong performance in REF-01 and REF-02.

**ML Insights:**  
The model predicts next-month sell-out will be **6,120 units** at the current price level.  
It also recommends a **-2.5% price change**, which could increase volume by **8–10%**.

**Supporting evidence:**  
- Revenue vs Price curve peaks around a slight price decrease.  
- Margin levels per category remain stable.  
- Trading partner comparison shows Liverpool is responsive to moderate price adjustments.

**Decision:**  
Ana decides to propose a **2% price decrease** to Liverpool, balancing ML recommendations with her business knowledge.  
This improves volume potential without hurting margins significantly.

This example demonstrates how the dashboard integrates  
**analytics + ML + business context → into a clear decision path**.
""")

with st.expander("### 6. Conclusion"):
    st.markdown("""
This dashboard satisfies the challenge’s objective by combining:
- Rich visual exploration  
- Business KPIs  
- Machine learning predictions  
- A transparent narrative for how users reach decisions  

It supports Whirlpool analysts by turning complex SellOut data into clear, 
actionable commercial insights.
""")
