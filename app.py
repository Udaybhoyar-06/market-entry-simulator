"""
============================================================
MARKET ENTRY STRATEGY SIMULATOR
Cloud Kitchen / Food Delivery · India · 15 Cities
Big 4 Consulting Framework | Data + AI Pipeline
============================================================
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Market Entry Simulator — India Cloud Kitchen",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .main { padding-top: 1rem; }
    .stMetric { background: #f8f9fa; border-radius: 8px; padding: 12px; }
    .block-container { padding-top: 2rem; }
    h1 { font-size: 1.8rem !important; }
    h2 { font-size: 1.3rem !important; }
    .stTabs [data-baseweb="tab"] { font-size: 14px; font-weight: 500; }
    div[data-testid="stDownloadButton"] button {
        background-color: #1a1a2e; color: white;
        border-radius: 6px; padding: 8px 20px;
    }
</style>
""", unsafe_allow_html=True)


# ── Data ──────────────────────────────────────────────────────
@st.cache_data
def load_data():
    return pd.DataFrame([
        {"City": "Delhi",       "State": "Delhi",           "Tier": 1, "Population_M": 19.8, "Avg_HH_Income_L": 12.8, "Delivery_Index": 9.0, "Young_Pop_Pct": 40, "Cloud_Kitchens": 920, "QSR_Chains": 480, "Dark_Kitchen_Rent_K": 48, "Labor_Index": 95,  "Logistics_Cost": 40},
        {"City": "Mumbai",      "State": "Maharashtra",     "Tier": 1, "Population_M": 20.7, "Avg_HH_Income_L": 13.2, "Delivery_Index": 9.2, "Young_Pop_Pct": 38, "Cloud_Kitchens": 850, "QSR_Chains": 420, "Dark_Kitchen_Rent_K": 55, "Labor_Index": 100, "Logistics_Cost": 42},
        {"City": "Bangalore",   "State": "Karnataka",       "Tier": 1, "Population_M": 12.8, "Avg_HH_Income_L": 14.1, "Delivery_Index": 9.5, "Young_Pop_Pct": 45, "Cloud_Kitchens": 780, "QSR_Chains": 380, "Dark_Kitchen_Rent_K": 52, "Labor_Index": 98,  "Logistics_Cost": 38},
        {"City": "Hyderabad",   "State": "Telangana",       "Tier": 1, "Population_M": 10.5, "Avg_HH_Income_L": 12.0, "Delivery_Index": 8.8, "Young_Pop_Pct": 42, "Cloud_Kitchens": 560, "QSR_Chains": 290, "Dark_Kitchen_Rent_K": 42, "Labor_Index": 88,  "Logistics_Cost": 36},
        {"City": "Chennai",     "State": "Tamil Nadu",      "Tier": 1, "Population_M": 10.1, "Avg_HH_Income_L": 11.5, "Delivery_Index": 8.5, "Young_Pop_Pct": 39, "Cloud_Kitchens": 490, "QSR_Chains": 260, "Dark_Kitchen_Rent_K": 40, "Labor_Index": 86,  "Logistics_Cost": 35},
        {"City": "Pune",        "State": "Maharashtra",     "Tier": 1, "Population_M": 7.2,  "Avg_HH_Income_L": 11.8, "Delivery_Index": 8.7, "Young_Pop_Pct": 46, "Cloud_Kitchens": 420, "QSR_Chains": 210, "Dark_Kitchen_Rent_K": 38, "Labor_Index": 82,  "Logistics_Cost": 33},
        {"City": "Ahmedabad",   "State": "Gujarat",         "Tier": 1, "Population_M": 7.6,  "Avg_HH_Income_L": 10.2, "Delivery_Index": 7.8, "Young_Pop_Pct": 37, "Cloud_Kitchens": 310, "QSR_Chains": 180, "Dark_Kitchen_Rent_K": 32, "Labor_Index": 75,  "Logistics_Cost": 30},
        {"City": "Jaipur",      "State": "Rajasthan",       "Tier": 2, "Population_M": 3.8,  "Avg_HH_Income_L": 6.8,  "Delivery_Index": 6.5, "Young_Pop_Pct": 35, "Cloud_Kitchens": 180, "QSR_Chains": 120, "Dark_Kitchen_Rent_K": 22, "Labor_Index": 62,  "Logistics_Cost": 28},
        {"City": "Lucknow",     "State": "Uttar Pradesh",   "Tier": 2, "Population_M": 3.4,  "Avg_HH_Income_L": 6.2,  "Delivery_Index": 6.0, "Young_Pop_Pct": 34, "Cloud_Kitchens": 160, "QSR_Chains": 110, "Dark_Kitchen_Rent_K": 20, "Labor_Index": 58,  "Logistics_Cost": 27},
        {"City": "Indore",      "State": "Madhya Pradesh",  "Tier": 2, "Population_M": 3.3,  "Avg_HH_Income_L": 6.5,  "Delivery_Index": 7.0, "Young_Pop_Pct": 37, "Cloud_Kitchens": 200, "QSR_Chains": 130, "Dark_Kitchen_Rent_K": 21, "Labor_Index": 60,  "Logistics_Cost": 26},
        {"City": "Chandigarh",  "State": "Punjab",          "Tier": 2, "Population_M": 1.2,  "Avg_HH_Income_L": 8.1,  "Delivery_Index": 7.2, "Young_Pop_Pct": 40, "Cloud_Kitchens": 95,  "QSR_Chains": 85,  "Dark_Kitchen_Rent_K": 28, "Labor_Index": 70,  "Logistics_Cost": 30},
        {"City": "Coimbatore",  "State": "Tamil Nadu",      "Tier": 2, "Population_M": 2.2,  "Avg_HH_Income_L": 7.0,  "Delivery_Index": 6.2, "Young_Pop_Pct": 36, "Cloud_Kitchens": 110, "QSR_Chains": 90,  "Dark_Kitchen_Rent_K": 20, "Labor_Index": 60,  "Logistics_Cost": 28},
        {"City": "Bhubaneswar", "State": "Odisha",          "Tier": 2, "Population_M": 1.0,  "Avg_HH_Income_L": 5.8,  "Delivery_Index": 5.5, "Young_Pop_Pct": 33, "Cloud_Kitchens": 55,  "QSR_Chains": 50,  "Dark_Kitchen_Rent_K": 15, "Labor_Index": 50,  "Logistics_Cost": 25},
        {"City": "Nagpur",      "State": "Maharashtra",     "Tier": 2, "Population_M": 2.9,  "Avg_HH_Income_L": 6.0,  "Delivery_Index": 5.8, "Young_Pop_Pct": 34, "Cloud_Kitchens": 140, "QSR_Chains": 100, "Dark_Kitchen_Rent_K": 18, "Labor_Index": 55,  "Logistics_Cost": 26},
        {"City": "Mysuru",      "State": "Karnataka",       "Tier": 3, "Population_M": 1.0,  "Avg_HH_Income_L": 4.5,  "Delivery_Index": 5.0, "Young_Pop_Pct": 32, "Cloud_Kitchens": 60,  "QSR_Chains": 55,  "Dark_Kitchen_Rent_K": 16, "Labor_Index": 52,  "Logistics_Cost": 25},
    ])


def normalize_10(series, invert=False):
    mn, mx = series.min(), series.max()
    if mx == mn:
        return pd.Series([5.0] * len(series), index=series.index)
    norm = (series - mn) / (mx - mn) * 9 + 1
    return (10 - norm + 1) if invert else norm


def compute_scores(df, w):
    df = df.copy()
    df["Population_Score"]  = normalize_10(df["Population_M"]).round(2)
    df["Income_Score"]      = normalize_10(df["Avg_HH_Income_L"]).round(2)

    demand_raw = (
        0.40 * normalize_10(df["Delivery_Index"]) +
        0.40 * normalize_10(df["Cloud_Kitchens"] / df["Population_M"], invert=False) +
        0.20 * normalize_10(df["Young_Pop_Pct"])
    )
    df["Demand_Score"] = normalize_10(demand_raw).round(2)

    comp_raw = (
        0.60 * normalize_10(df["Cloud_Kitchens"] / df["Population_M"]) +
        0.40 * normalize_10(df["QSR_Chains"] / df["Population_M"])
    )
    df["Competition_Score"] = normalize_10(comp_raw).round(2)

    cost_raw = (
        0.50 * normalize_10(df["Dark_Kitchen_Rent_K"]) +
        0.30 * normalize_10(df["Labor_Index"]) +
        0.20 * normalize_10(df["Logistics_Cost"])
    )
    df["Cost_Index"] = normalize_10(cost_raw).round(2)

    mai_raw = (
        w["pop"]  * df["Population_Score"] +
        w["inc"]  * df["Income_Score"] +
        w["dem"]  * df["Demand_Score"] -
        w["cost"] * df["Cost_Index"] -
        w["comp"] * df["Competition_Score"]
    )
    df["MAI_Score"] = normalize_10(mai_raw).round(2)

    def rec(s):
        if s >= 7.5:  return "🟢 Strong Entry"
        elif s >= 5.5: return "🟡 Conditional Entry"
        elif s >= 3.5: return "🟠 Monitor & Wait"
        else:          return "🔴 Avoid"

    df["Recommendation"] = df["MAI_Score"].apply(rec)
    return df.sort_values("MAI_Score", ascending=False).reset_index(drop=True)


# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎛️ MAI Weight Simulator")
    st.caption("Drag sliders to recalculate rankings in real time")
    st.markdown("---")

    w_pop  = st.slider("➕ Population Weight",   0.0, 0.5, 0.30, 0.05)
    w_inc  = st.slider("➕ Income Weight",        0.0, 0.5, 0.20, 0.05)
    w_dem  = st.slider("➕ Demand Score Weight",  0.0, 0.5, 0.30, 0.05)
    w_cost = st.slider("➖ Cost Index Weight",    0.0, 0.5, 0.20, 0.05)
    w_comp = st.slider("➖ Competition Weight",   0.0, 0.5, 0.15, 0.05)

    st.markdown("---")
    total_pos = w_pop + w_inc + w_dem
    total_neg = w_cost + w_comp
    st.markdown(f"**Positive weights sum:** `{total_pos:.2f}`")
    st.markdown(f"**Negative weights sum:** `{total_neg:.2f}`")
    st.markdown("---")
    st.markdown("### 📐 Formula")
    st.markdown("""
```
MAI =
  w₁ × Population Score
+ w₂ × Income Score
+ w₃ × Demand Score
− w₄ × Cost Index
− w₅ × Competition Score
```
*(All inputs normalised 1–10)*
    """)
    st.markdown("---")
    st.caption("🏢 Big 4 Analytics Framework · FY 2024–25")
    st.caption("Built with Streamlit + Plotly")

weights = {"pop": w_pop, "inc": w_inc, "dem": w_dem, "cost": w_cost, "comp": w_comp}

# ── Load & compute ────────────────────────────────────────────
raw = load_data()
df  = compute_scores(raw, weights)

# ── Page header ───────────────────────────────────────────────
st.title("🍽️ Market Entry Strategy Simulator")
st.markdown("**Cloud Kitchen / Food Delivery · India · 15 Cities · FY 2024–25**")
st.caption("A Big 4-style data + AI pipeline to simulate market attractiveness for cloud kitchen entry")
st.markdown("---")

# ── KPI metrics ───────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
strong = df[df.MAI_Score >= 7.5]
cond   = df[(df.MAI_Score >= 5.5) & (df.MAI_Score < 7.5)]
avoid  = df[df.MAI_Score < 3.5]
top    = df.iloc[0]

k1.metric("🏙️ Cities Analysed",  "15",                         "Tier 1 / 2 / 3")
k2.metric("🟢 Strong Entry",      str(len(strong)),             "MAI ≥ 7.5")
k3.metric("🟡 Conditional Entry", str(len(cond)),               "MAI 5.5 – 7.5")
k4.metric("🔴 Avoid",             str(len(avoid)),              "MAI < 3.5")
k5.metric("🏆 Top City",          top["City"],                  f"MAI {top['MAI_Score']}")

st.markdown("---")

# ── Tabs ──────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊  City Rankings",
    "📈  Score Charts",
    "🏙️  Pune Case Study",
    "📋  Methodology"
])


# ═════════════════════════════════════════════════════════════
# TAB 1 — CITY RANKINGS
# ═════════════════════════════════════════════════════════════
with tab1:
    st.subheader("Market Attractiveness Index — All 15 Cities")
    st.caption("Rankings update live when you move the sidebar sliders")

    col_f1, col_f2, col_f3 = st.columns([2, 2, 3])
    with col_f1:
        tier_filter = st.multiselect("Filter by Tier", [1, 2, 3], default=[1, 2, 3], key="tf")
    with col_f2:
        rec_filter = st.multiselect(
            "Filter by Recommendation",
            ["🟢 Strong Entry", "🟡 Conditional Entry", "🟠 Monitor & Wait", "🔴 Avoid"],
            default=["🟢 Strong Entry", "🟡 Conditional Entry", "🟠 Monitor & Wait", "🔴 Avoid"],
            key="rf"
        )
    with col_f3:
        search = st.text_input("🔍 Search city", "", key="search")

    filtered = df[df["Tier"].isin(tier_filter) & df["Recommendation"].isin(rec_filter)]
    if search:
        filtered = filtered[filtered["City"].str.contains(search, case=False)]

    display_cols = [
        "City", "State", "Tier", "Population_M", "Avg_HH_Income_L",
        "Population_Score", "Income_Score", "Demand_Score",
        "Competition_Score", "Cost_Index", "MAI_Score", "Recommendation"
    ]
    rename_map = {
        "Population_M": "Pop (M)", "Avg_HH_Income_L": "Income (₹L)",
        "Population_Score": "Pop Score", "Income_Score": "Inc Score",
        "Demand_Score": "Demand", "Competition_Score": "Comp",
        "Cost_Index": "Cost", "MAI_Score": "MAI"
    }

    def color_mai(val):
        if isinstance(val, float):
            if val >= 7.5:  return "background-color:#eaf3de; color:#3b6d11; font-weight:600"
            elif val >= 5.5: return "background-color:#faeeda; color:#854f0b; font-weight:600"
            elif val >= 3.5: return "background-color:#faece7; color:#993c1d"
            else:            return "background-color:#fcebeb; color:#a32d2d"
        return ""

    display_df = filtered[display_cols].rename(columns=rename_map).round(2)
    styled = display_df.style.map(color_mai, subset=["MAI"])
    st.dataframe(styled, use_container_width=True, height=480)

    st.markdown("---")
    dl_col1, dl_col2 = st.columns([1, 4])
    with dl_col1:
        csv_bytes = filtered[display_cols].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_bytes,
            file_name="market_entry_master_dataset.csv",
            mime="text/csv"
        )


# ═════════════════════════════════════════════════════════════
# TAB 2 — CHARTS
# ═════════════════════════════════════════════════════════════
with tab2:
    st.subheader("Visual Score Analysis")

    # --- MAI Bar Chart ---
    st.markdown("#### MAI Score — All 15 Cities Ranked")
    color_seq = []
    for s in df.MAI_Score:
        if s >= 7.5:  color_seq.append("#639922")
        elif s >= 5.5: color_seq.append("#BA7517")
        elif s >= 3.5: color_seq.append("#D85A30")
        else:          color_seq.append("#E24B4A")

    fig_bar = go.Figure(go.Bar(
        x=df["MAI_Score"], y=df["City"],
        orientation="h",
        marker_color=color_seq,
        text=df["MAI_Score"].apply(lambda x: f"{x:.2f}"),
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>MAI Score: %{x:.2f}<extra></extra>"
    ))
    fig_bar.update_layout(
        height=520, xaxis_range=[0, 12],
        xaxis_title="MAI Score (1–10)",
        yaxis=dict(autorange="reversed"),
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=60, t=20, b=40)
    )
    fig_bar.add_vline(x=7.5, line_dash="dot", line_color="#639922",  annotation_text="Strong Entry ≥7.5",  annotation_position="top right")
    fig_bar.add_vline(x=5.5, line_dash="dot", line_color="#BA7517",  annotation_text="Conditional ≥5.5",  annotation_position="top right")
    fig_bar.add_vline(x=3.5, line_dash="dot", line_color="#D85A30",  annotation_text="Monitor ≥3.5",      annotation_position="top right")
    st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")
    c1, c2 = st.columns(2)

    # --- Radar ---
    with c1:
        st.markdown("#### Score Radar — Top 6 Cities")
        top6 = df.head(6)
        categories = ["Population_Score", "Income_Score", "Demand_Score", "Competition_Score", "Cost_Index"]
        cat_labels  = ["Population", "Income", "Demand", "Competition", "Cost"]
        colors6 = ["#378ADD", "#639922", "#BA7517", "#E24B4A", "#7F77DD", "#1D9E75"]
        fig_radar = go.Figure()
        for i, (_, row) in enumerate(top6.iterrows()):
            vals = [row[c] for c in categories] + [row[categories[0]]]
            fig_radar.add_trace(go.Scatterpolar(
                r=vals, theta=cat_labels + [cat_labels[0]],
                fill="toself", name=row["City"],
                line_color=colors6[i % len(colors6)], opacity=0.65
            ))
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            height=380, showlegend=True,
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=-0.15)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    # --- Bubble ---
    with c2:
        st.markdown("#### Population vs Income Bubble")
        fig_bubble = px.scatter(
            df, x="Population_M", y="Avg_HH_Income_L",
            size="MAI_Score", color="Recommendation", text="City",
            hover_data=["MAI_Score", "Tier", "Demand_Score"],
            color_discrete_map={
                "🟢 Strong Entry":     "#639922",
                "🟡 Conditional Entry":"#BA7517",
                "🟠 Monitor & Wait":   "#D85A30",
                "🔴 Avoid":            "#E24B4A"
            },
            labels={"Population_M": "Population (M)", "Avg_HH_Income_L": "Avg HH Income (₹L)"},
            height=380
        )
        fig_bubble.update_traces(textposition="top center", textfont_size=9)
        fig_bubble.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=-0.25, font_size=10)
        )
        st.plotly_chart(fig_bubble, use_container_width=True)

    st.markdown("---")
    # --- Stacked Score Breakdown ---
    st.markdown("#### Score Component Breakdown — Top 8 Cities")
    top8 = df.head(8)
    fig_stack = go.Figure()
    components = [
        ("Population_Score", "#378ADD", "Population"),
        ("Income_Score",     "#639922", "Income"),
        ("Demand_Score",     "#BA7517", "Demand"),
    ]
    neg_components = [
        ("Cost_Index",        "#D85A30", "−Cost"),
        ("Competition_Score", "#E24B4A", "−Competition"),
    ]
    for col, color, name in components:
        fig_stack.add_trace(go.Bar(
            name=name, x=top8["City"], y=top8[col],
            marker_color=color, opacity=0.85
        ))
    for col, color, name in neg_components:
        fig_stack.add_trace(go.Bar(
            name=name, x=top8["City"], y=-top8[col],
            marker_color=color, opacity=0.75
        ))
    fig_stack.update_layout(
        barmode="relative", height=360,
        yaxis_title="Score contribution",
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=1.1),
        margin=dict(t=40)
    )
    st.plotly_chart(fig_stack, use_container_width=True)


# ═════════════════════════════════════════════════════════════
# TAB 3 — PUNE CASE STUDY
# ═════════════════════════════════════════════════════════════
with tab3:
    pune = df[df.City == "Pune"].iloc[0]

    st.subheader("🏙️ Pune — Deep Dive Case Study")
    st.markdown("**Why Pune is the best risk-adjusted entry city despite ranking #6 on MAI**")
    st.caption("Sources: IMARC Group, JLL Commercial Leasing 2024, Maharashtra Economic Survey 2023–24, Mobility Foresights")
    st.markdown("---")

    # KPIs
    p1, p2, p3, p4, p5 = st.columns(5)
    p1.metric("MAI Score",         f"{pune.MAI_Score}/10",  "Conditional Entry")
    p2.metric("Population (2024)", "73.5L",                  "+1.2% CAGR")
    p3.metric("IT Workforce",      "~7L+",                   "Hinjewadi · Kharadi")
    p4.metric("Dark Kitchen Rent", "₹38K/mo",                "31% cheaper vs Mumbai")
    p5.metric("Young Pop (18–35)", "46%",                    "Highest in dataset")

    st.markdown("---")

    # Score comparison
    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("#### Pune Score vs 15-City Average")
        score_cols  = ["Population_Score", "Income_Score", "Demand_Score", "Competition_Score", "Cost_Index"]
        score_names = ["Population", "Income", "Demand", "Competition (↓)", "Cost (↓)"]
        pune_vals   = [pune[c] for c in score_cols]
        avg_vals    = [df[c].mean() for c in score_cols]

        fig_comp = go.Figure(data=[
            go.Bar(name="Pune",         x=score_names, y=pune_vals, marker_color="#378ADD"),
            go.Bar(name="15-City Avg",  x=score_names, y=avg_vals,  marker_color="#D3D1C7"),
        ])
        fig_comp.update_layout(
            barmode="group", height=320,
            yaxis_range=[0, 11],
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=1.1)
        )
        st.plotly_chart(fig_comp, use_container_width=True)

    with col_r:
        st.markdown("#### Real Demand Signals")
        signals = pd.DataFrame({
            "Signal":  [
                "National order volume rank",
                "Swiggy Bolt pilot city (Oct 2024)",
                "Young population 18–35",
                "West India food service market share",
                "Pune nominal GDP (2022–23)",
                "Commercial leasing growth (2024)",
            ],
            "Value":   ["Top 5", "1 of 6 cities", "46%", "44.9% of India", "₹4.18L Cr", "+40% YoY"],
            "Rating":  ["✅ Strong", "✅ Strong", "✅ Strong", "✅ Strong", "✅ Strong", "⚡ Leading Indicator"],
        })
        st.dataframe(signals, use_container_width=True, hide_index=True, height=260)
        st.caption("Swiggy Bolt chose Pune as 1 of only 6 national pilot cities — a direct platform vote of confidence")

    st.markdown("---")

    # Unit economics
    st.markdown("#### Unit Economics — Monthly P&L Scenarios")
    econ = pd.DataFrame({
        "Scenario":        ["Conservative (Mo 1–3)", "Base (Mo 4–9)", "Optimised (Mo 10+)"],
        "Orders/Day":      [65, 110, 160],
        "AOV (₹)":         [240, 260, 280],
        "Monthly GMV":     ["₹4.68L", "₹8.58L", "₹13.44L"],
        "Commission 25%":  ["−₹1.17L", "−₹2.15L", "−₹3.36L"],
        "Net Revenue":     ["₹3.51L", "₹6.44L", "₹10.08L"],
        "OpEx":            ["₹3.50L", "₹3.80L", "₹4.10L"],
        "EBITDA":          ["~Breakeven", "₹2.64L (31%)", "₹5.98L (59%)"],
    })
    st.dataframe(econ, use_container_width=True, hide_index=True)
    st.caption("OpEx: Rent ₹38K + Labor ₹1.2L (3 cooks + 1 manager) + COGS ~42%. Optimised scenario assumes 15% ONDC share reducing blended commission to ~20%.")

    st.markdown("---")

    # IT Zones
    st.markdown("#### Key IT Delivery Corridors")
    zones = pd.DataFrame({
        "Zone":           ["Hinjewadi / Wakad", "Kharadi / Viman Nagar", "Baner / Balewadi",
                           "Magarpatta / Hadapsar", "Koregaon Pk / Kalyani Nagar", "FC Road / Deccan"],
        "Priority":       ["🔴 Highest", "🔴 Highest", "🟡 Medium",
                           "🟡 Medium", "🔵 Premium", "🟢 Volume"],
        "Key Employers":  ["Infosys, Wipro, TCS, Persistent", "UBS, Barclays, Citi, LTI",
                           "Product startups, flex offices", "Cybercity IT township",
                           "Premium residential & F&B", "Symbiosis, COEP, Fergusson"],
        "Entry Strategy": ["Anchor dark kitchen #1 — IT lunch", "Anchor dark kitchen #2 — BFSI premium",
                           "Phase 2 expansion", "Captive lunchtime play",
                           "Premium cuisine brands (₹350+ AOV)", "Student meal boxes (₹150 AOV)"],
    })
    st.dataframe(zones, use_container_width=True, hide_index=True)

    st.markdown("---")

    # Playbook
    st.markdown("#### 5-Step Entry Playbook")
    steps = [
        ("1", "Anchor in Hinjewadi or Kharadi first",
         "Highest IT worker density. Target 1 dark kitchen, ~300 sqft, ₹38K/month. Go live on Swiggy + Zomato simultaneously. KPI: 80 orders/day by end of Month 1."),
        ("2", "Differentiate on cuisine white space",
         "Pune is oversupplied in biryani & North Indian. White spaces: healthy office bowls, South Indian tiffin, continental breakfast boxes, Korean/Japanese bowls for premium IT corridors."),
        ("3", "Run multi-brand from Day 1",
         "Operate 2–3 virtual brands from 1 kitchen (Rebel Foods model). Healthy bowls (IT lunch) + comfort food brand (late-night) + breakfast tiffin. Maximises kitchen utilisation and CAC efficiency."),
        ("4", "List on ONDC to cut commission burn",
         "ONDC is active in Pune and growing. Reduces blended commission from 25% → ~18%. Rebel Foods and Domino's already live on ONDC. Structural tailwind through 2026 as platform matures."),
        ("5", "Expand west-to-east after Month 6",
         "Proven playbook: Hinjewadi (west) → Kharadi (east) → student belt (Deccan/FC Road). Use pilot kitchen demand data to calibrate cuisine mix before committing capex to next unit."),
    ]
    for num, title, detail in steps:
        with st.expander(f"Step {num} — {title}"):
            st.write(detail)

    st.markdown("---")
    st.markdown("#### Risk Register")
    risks = pd.DataFrame({
        "Risk":       ["Competition intensifying", "Rising real estate costs", "Platform dependency", "Demand seasonality"],
        "Level":      ["Medium", "Medium", "High", "Low"],
        "Detail":     [
            "Rebel Foods, EatClub, Swiggy Bolt all active. Competition Score will likely rise from 4.08 → 5.5+ by 2026.",
            "Hinjewadi/Kharadi rents +4% QoQ in 2024 (JLL). Lock 2–3 year leases now before metro premium.",
            "Swiggy + Zomato control 80%+ of delivery. 25–30% commission compresses margins. Mitigate via ONDC.",
            "IT workforce drops ~20% Dec–Jan. Offset with student belt promos and festive meal kits.",
        ]
    })
    st.dataframe(risks, use_container_width=True, hide_index=True)

    st.info("💡 **Consultant's verdict:** Pune is the only city in this dataset where an operator can realistically achieve breakeven at <70 orders/day from a single kitchen. Enter Pune before Hyderabad or Chennai if capital is constrained.")


# ═════════════════════════════════════════════════════════════
# TAB 4 — METHODOLOGY
# ═════════════════════════════════════════════════════════════
with tab4:
    st.subheader("Data Sources & Methodology")

    st.markdown("### MAI Formula")
    st.code("""
MAI = (w₁ × Population Score)
    + (w₂ × Income Score)
    + (w₃ × Demand Score)
    − (w₄ × Cost Index)
    − (w₅ × Competition Score)

All scores normalised to 1–10 scale using min-max normalisation.
    """)

    st.markdown("### Default Weights & Rationale")
    weights_df = pd.DataFrame({
        "Factor":    ["Population Score", "Demand Score", "Income Score", "Cost Index", "Competition Score"],
        "Weight":    [0.30, 0.30, 0.20, -0.20, -0.15],
        "Rationale": [
            "Cloud kitchens are volume businesses — scale drives profitability even at thin margins",
            "Proven delivery culture required — demand without supply infrastructure is not actionable",
            "Affects AOV and premium cuisine viability — lower income cities still order but at lower AOV",
            "Rent + labor destroys unit economics — a 15% rent saving can swing EBITDA by 4–6%",
            "Market saturation destroys pricing power — some competition is healthy (proves market exists)",
        ]
    })
    st.dataframe(weights_df, use_container_width=True, hide_index=True)

    st.markdown("### Score Engineering")
    st.markdown("""
| Score | Components | Logic |
|---|---|---|
| **Population Score** | Population_M | Min-max normalised |
| **Income Score** | Avg_HH_Income_L | Min-max normalised |
| **Demand Score** | Delivery Index (40%) + Restaurant Density proxy (40%) + Youth % (20%) | Composite, then normalised |
| **Competition Score** | Cloud Kitchens/Pop (60%) + QSR Chains/Pop (40%) | Per-capita density, normalised |
| **Cost Index** | Rent (50%) + Labor Index (30%) + Logistics Cost (20%) | Weighted composite, normalised |
    """)

    st.markdown("### Data Sources")
    sources = pd.DataFrame({
        "Data Category":      ["Demographic & Income", "Food Delivery Demand", "Competitor Data",
                               "Cost Data", "Pune-Specific"],
        "Source":             [
            "Census 2011 + MOSPI GSDP + Maharashtra Economic Survey 2023–24",
            "IMARC Group India Food Delivery Market 2024 · Mobility Foresights · Renub Research",
            "Industry estimates · Rebel Foods · EatClub · Inc42 filings",
            "Magicbricks/99acres commercial listings proxies · Labour Bureau indices",
            "JLL Commercial Leasing Report 2024 · Maharashtra Economic Survey · Swiggy/Zomato press releases",
        ],
        "Assumptions": [
            "Avg HH income estimated from Tier classification where city-level data unavailable",
            "Delivery Index = proxy for Swiggy/Zomato GMV penetration per city (1–10 scale)",
            "Cloud kitchen count estimated from industry reports + market maturity classification",
            "Dark kitchen rent = 300 sqft commercial kitchen space (monthly market rate)",
            "IT workforce estimate from Hinjewadi IT Park + EON IT Park official capacity figures",
        ]
    })
    st.dataframe(sources, use_container_width=True, hide_index=True)

    st.markdown("### Recommendation Thresholds")
    thresholds = pd.DataFrame({
        "Label":       ["🟢 Strong Entry", "🟡 Conditional Entry", "🟠 Monitor & Wait", "🔴 Avoid"],
        "MAI Range":   ["≥ 7.5", "5.5 – 7.4", "3.5 – 5.4", "< 3.5"],
        "Action":      [
            "Enter immediately — full capital deployment recommended",
            "Enter with phased investment — validate demand with 1 pilot kitchen first",
            "Track quarterly — re-evaluate when delivery index crosses 7.5",
            "Do not enter in current cycle — revisit in 18–24 months",
        ]
    })
    st.dataframe(thresholds, use_container_width=True, hide_index=True)

    st.info("💡 Use the sidebar sliders to change weights and see how city rankings shift in real time. All scores recompute dynamically.")
