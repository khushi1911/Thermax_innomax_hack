
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ThermaSense AI | Industrial Intelligence",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "backend" / "data"

BG = "#0B1725"
PANEL = "#142A40"
PANEL2 = "#1B3851"
TEAL = "#25C6B0"
BLUE = "#7795FF"
WHITE = "#F4F7FB"
MUTED = "#B9CAD8"
ORANGE = "#F5B942"
RED = "#FF7777"
GREEN = "#52D6A5"


# =========================================================
# 2. DATA LOADING
# =========================================================

@st.cache_data
def load_csv(filename):
    path = DATA / filename

    if not path.exists():
        st.error(f"Dataset missing: {filename}")
        st.stop()

    return pd.read_csv(path)


df = load_csv("processed_data.csv")
assets = load_csv("industrial_assets.csv")
analytics = load_csv("analytics_data.csv")

df.columns = df.columns.str.strip()
assets.columns = assets.columns.str.strip()

if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )
    df = df.dropna(subset=["timestamp"]).sort_values("timestamp")

required = [
    "temperature", "pressure", "steam_flow",
    "fuel_flow", "energy_consumption"
]

missing = [c for c in required if c not in df.columns]

if missing:
    st.error(f"Missing sensor columns: {', '.join(missing)}")
    st.stop()


# =========================================================
# 3. GLOBAL CSS
# =========================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background: #0B1725;
    color: #F4F7FB;
}

[data-testid="stHeader"] {
    background: #0B1725;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #142A40;
}

[data-testid="stSidebar"] * {
    color: #F4F7FB !important;
}

[data-testid="stSidebar"] hr {
    border-color: #36516A;
}

/* Headings */

h1, h2, h3, h4 {
    color: #F4F7FB !important;
    font-weight: 650 !important;
}

/* General text */

.stApp p,
.stApp label,
.stApp li {
    color: #DCE6EF;
}

[data-testid="stCaptionContainer"] * {
    color: #AFC2D2 !important;
}

/* Metric cards */

[data-testid="stMetric"] {
    background: #142A40;
    border: 1px solid #29465F;
    border-radius: 13px;
    padding: 18px;
}

[data-testid="stMetricLabel"] * {
    color: #B9CAD8 !important;
}

[data-testid="stMetricValue"] * {
    color: #FFFFFF !important;
}

[data-testid="stMetricDelta"] * {
    color: #52D6A5 !important;
}

/* ALERTS: critical text visibility fix */

[data-testid="stAlert"] {
    border-radius: 11px;
    border: 1px solid #52677B;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span,
[data-testid="stAlert"] li {
    color: #142A40 !important;
    font-weight: 550 !important;
}

/* Sidebar status boxes */

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] div,
[data-testid="stSidebar"] [data-testid="stAlert"] span {
    color: #142A40 !important;
}

/* Charts */

[data-testid="stPlotlyChart"] {
    background: #142A40;
    border: 1px solid #29465F;
    border-radius: 12px;
    padding: 8px;
}

/* Tables */

[data-testid="stDataFrame"] {
    border: 1px solid #29465F;
    border-radius: 10px;
}

/* Inputs */

.stSelectbox label,
.stSlider label,
.stDateInput label {
    color: #F4F7FB !important;
}

[data-baseweb="select"] > div {
    background: #1B3851;
    color: white;
}

.stTextInput input {
    background: #1B3851;
    color: white;
}

/* Buttons */

.stDownloadButton button {
    background: #1A796F;
    color: white;
    border: 1px solid #25C6B0;
    border-radius: 8px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background: #25A997;
    color: white;
}

/* Dividers */

hr {
    border-color: #29465F;
}

/* Radio buttons */

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 5px 0;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. REUSABLE FUNCTIONS
# =========================================================

def chart_style(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,

        font=dict(
            family="Arial",
            size=13,
            color=WHITE
        ),

        title=dict(
            font=dict(size=19, color=WHITE)
        ),

        xaxis=dict(
            title_font=dict(color=WHITE),
            tickfont=dict(color=WHITE),
            gridcolor="#36516A",
            zerolinecolor="#36516A"
        ),

        yaxis=dict(
            title_font=dict(color=WHITE),
            tickfont=dict(color=WHITE),
            gridcolor="#36516A",
            zerolinecolor="#36516A"
        ),

        legend=dict(
            font=dict(color=WHITE),
            bgcolor=PANEL
        ),

        hoverlabel=dict(
            bgcolor=PANEL2,
            font_color=WHITE
        ),

        margin=dict(l=50, r=25, t=65, b=50),
        height=height
    )

    return fig


def metric_card(label, value, help_text=None):
    st.metric(label, value, help=help_text)


def page_header(title, description):
    st.title(title)
    st.caption(description)
    st.divider()


def show_table(data, height=350):
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True,
        height=height
    )


# =========================================================
# 5. SIDEBAR
# =========================================================

st.sidebar.markdown(
    "<h2 style='color:#25C6B0'>🏭 ThermaSense AI</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("INDUSTRIAL INTELLIGENCE PLATFORM")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Boiler Monitoring",
        "Energy Forecasting",
        "Anomaly Detection",
        "Climate Intelligence",
        "Optimisation",
        "Sustainability"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### SYSTEM STATUS")

st.sidebar.success("Sensor datasets loaded")

st.sidebar.caption(
    f"Sensor records: {len(df):,}"
)

st.sidebar.caption(
    f"Industrial assets: {len(assets)}"
)

st.sidebar.divider()

st.sidebar.markdown("### DOWNLOAD DATA")

st.sidebar.download_button(
    "↓ Sensor Dataset",
    df.to_csv(index=False).encode("utf-8"),
    "sensor_data.csv",
    "text/csv",
    use_container_width=True
)

st.sidebar.download_button(
    "↓ Asset Dataset",
    assets.to_csv(index=False).encode("utf-8"),
    "industrial_assets.csv",
    "text/csv",
    use_container_width=True
)

st.sidebar.divider()

st.sidebar.caption(
    "ThermaSense AI | Innovation Challenge 2026"
)


# =========================================================
# 6. OVERVIEW
# =========================================================

if page == "Overview":

    page_header(
        "Industrial Intelligence Dashboard",
        "A unified overview of industrial energy, boiler performance "
        "and infrastructure intelligence."
    )

    st.subheader("Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Energy",
        f"{df.energy_consumption.sum():,.0f}"
    )

    c2.metric(
        "Total Fuel",
        f"{df.fuel_flow.sum():,.0f}"
    )

    c3.metric(
        "Average Temperature",
        f"{df.temperature.mean():.1f} °C"
    )

    c4.metric(
        "Industrial Assets",
        len(assets)
    )

    st.subheader("Operational Indicators")

    a, b, c = st.columns(3)

    a.metric("Average Pressure", f"{df.pressure.mean():.2f}")
    b.metric("Average Steam Flow", f"{df.steam_flow.mean():.2f}")
    c.metric("Average Power", f"{df.power_kw.mean():.2f} kW"
             if "power_kw" in df.columns else "N/A")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Energy Consumption")

        fig = px.line(
            df.head(168),
            x="timestamp",
            y="energy_consumption",
            title="Historical Energy Trend",
            color_discrete_sequence=[TEAL]
        )

        st.plotly_chart(
            chart_style(fig),
            use_container_width=True
        )

    with right:

        st.subheader("Boiler Temperature")

        fig = px.line(
            df.head(168),
            x="timestamp",
            y="temperature",
            title="Temperature Trend",
            color_discrete_sequence=[BLUE]
        )

        st.plotly_chart(
            chart_style(fig),
            use_container_width=True
        )

    st.subheader("Industrial Asset Overview")
    show_table(assets)


# =========================================================
# 7. BOILER MONITORING
# =========================================================

elif page == "Boiler Monitoring":

    page_header(
        "Boiler Performance Monitoring",
        "Monitor key boiler parameters and historical sensor behaviour."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Temperature", f"{df.temperature.mean():.2f} °C")
    c2.metric("Pressure", f"{df.pressure.mean():.2f}")
    c3.metric("Steam Flow", f"{df.steam_flow.mean():.2f}")
    c4.metric("Fuel Flow", f"{df.fuel_flow.mean():.2f}")

    st.divider()

    st.subheader("Sensor Analytics")

    parameter = st.selectbox(
        "Select sensor parameter",
        [
            "temperature",
            "pressure",
            "steam_flow",
            "fuel_flow",
            "energy_consumption"
        ] + (["power_kw"] if "power_kw" in df.columns else [])
    )

    fig = px.line(
        df.head(1000),
        x="timestamp",
        y=parameter,
        title=f"{parameter.replace('_', ' ').title()} Monitoring",
        color_discrete_sequence=[TEAL]
    )

    st.plotly_chart(
        chart_style(fig, 450),
        use_container_width=True
    )

    st.subheader("Latest Sensor Readings")
    show_table(df.tail(30))


# =========================================================
# 8. ENERGY FORECASTING
# =========================================================

elif page == "Energy Forecasting":

    page_header(
        "AI Energy Forecasting",
        "Analyse historical energy behaviour and baseline trends."
    )

    st.info(
        "The current preview uses a rolling-average baseline. "
        "It is not yet an actual XGBoost prediction."
    )

    window = st.slider(
        "Baseline window",
        min_value=6,
        max_value=72,
        value=24
    )

    history = df[
        ["timestamp", "energy_consumption"]
    ].copy()

    history["baseline"] = (
        history.energy_consumption
        .rolling(window)
        .mean()
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=history.tail(500).timestamp,
            y=history.tail(500).energy_consumption,
            name="Actual Energy",
            line=dict(color=TEAL, width=2)
        )
    )

    fig.add_trace(
        go.Scatter(
            x=history.tail(500).timestamp,
            y=history.tail(500).baseline,
            name="Rolling Baseline",
            line=dict(color=ORANGE, width=2, dash="dash")
        )
    )

    fig.update_layout(
        title="Energy Consumption Analysis",
        xaxis_title="Time",
        yaxis_title="Energy Consumption"
    )

    st.plotly_chart(
        chart_style(fig, 450),
        use_container_width=True
    )

    st.subheader("Forecasting Statistics")

    a, b = st.columns(2)

    a.metric(
        "Average Energy",
        f"{df.energy_consumption.mean():,.2f}"
    )

    b.metric(
        "Maximum Energy",
        f"{df.energy_consumption.max():,.2f}"
    )


# =========================================================
# 9. ANOMALY DETECTION
# =========================================================

elif page == "Anomaly Detection":

    page_header(
        "Industrial Anomaly Detection",
        "Identify unusual patterns in industrial sensor readings."
    )

    if "anomaly" not in df.columns:

        st.warning(
            "Anomaly labels are not available in the processed dataset. "
            "Connect the Isolation Forest model to enable this section."
        )

    else:

        anomalies = df[df.anomaly == 1]

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Records", f"{len(df):,}")
        c2.metric("Anomalies", f"{len(anomalies):,}")
        c3.metric(
            "Anomaly Rate",
            f"{len(anomalies) / max(len(df), 1) * 100:.2f}%"
        )

        st.divider()

        sample = df.head(1500).copy()

        sample["Reading Type"] = sample.anomaly.map({
            0: "Normal",
            1: "Anomaly"
        })

        fig = px.scatter(
            sample,
            x="temperature",
            y="pressure",
            color="Reading Type",
            title="Temperature vs Pressure",
            color_discrete_map={
                "Normal": TEAL,
                "Anomaly": RED
            }
        )

        st.plotly_chart(
            chart_style(fig, 450),
            use_container_width=True
        )

        st.subheader("Detected Anomaly Records")
        show_table(anomalies.tail(100))

        st.caption(
            "These labels come from the current dataset. "
            "Live Isolation Forest inference requires model integration."
        )


# =========================================================
# 10. CLIMATE INTELLIGENCE
# =========================================================

elif page == "Climate Intelligence":

    page_header(
        "Climate & Infrastructure Intelligence",
        "Understand climate vulnerability across industrial assets."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Assets", len(assets))

    if "risk_level" in assets.columns:

        c2.metric(
            "High Risk Assets",
            int((assets.risk_level == "High").sum())
        )

    if "climate_risk_score" in assets.columns:

        c3.metric(
            "Average Risk Score",
            f"{assets.climate_risk_score.mean():.2f}"
        )

    st.divider()

    if {"latitude", "longitude"}.issubset(assets.columns):

        st.subheader("Industrial Asset Risk Map")

        if "risk_level" in assets.columns:

            fig = px.scatter_geo(
                assets,
                lat="latitude",
                lon="longitude",
                color="risk_level",
                hover_name="asset_name" if "asset_name" in assets.columns else None,
                scope="asia",
                color_discrete_map={
                    "Low": GREEN,
                    "Medium": ORANGE,
                    "High": RED
                },
                title="Industrial Infrastructure Risk Distribution"
            )

        else:

            fig = px.scatter_geo(
                assets,
                lat="latitude",
                lon="longitude",
                scope="asia",
                title="Industrial Asset Locations"
            )

        fig.update_geos(
            center={"lat": 20, "lon": 78},
            projection_scale=4
        )

        st.plotly_chart(
            chart_style(fig, 500),
            use_container_width=True
        )

    else:

        st.warning(
            "Latitude and longitude are unavailable in the asset dataset."
        )

    st.subheader("Industrial Asset Details")
    show_table(assets)


# =========================================================
# 11. OPTIMISATION
# =========================================================

elif page == "Optimisation":

    page_header(
        "Energy Optimisation Intelligence",
        "Identify potential operational efficiency opportunities."
    )

    if "fuel_per_steam" in df.columns:

        avg_fuel = df.fuel_per_steam.mean()

        st.metric(
            "Average Fuel per Steam Unit",
            f"{avg_fuel:.4f}"
        )

        threshold = df.fuel_per_steam.quantile(0.90)

        inefficient = df[
            df.fuel_per_steam > threshold
        ]

        st.subheader("Operational Recommendations")

        st.warning(
            f"{len(inefficient):,} records exceed the historical "
            "90th percentile for fuel-per-steam ratio. "
            "Review these operating periods."
        )

        st.info(
            "Review unusual temperature and pressure patterns "
            "alongside fuel consumption."
        )

        st.success(
            "Compare fuel and steam ratios over time to identify "
            "potential opportunities for improved efficiency."
        )

        st.subheader("High Fuel-per-Steam Records")

        columns = [
            c for c in [
                "timestamp",
                "fuel_flow",
                "steam_flow",
                "fuel_per_steam"
            ] if c in inefficient.columns
        ]

        show_table(inefficient[columns].head(100))

    else:

        st.warning(
            "Fuel-per-steam feature is unavailable. "
            "Check the preprocessing pipeline."
        )

    st.caption(
        "Recommendations are prototype decision-support insights, "
        "not verified engineering instructions."
    )


# =========================================================
# 12. SUSTAINABILITY
# =========================================================

elif page == "Sustainability":

    page_header(
        "Sustainability & Carbon Analytics",
        "Explore energy usage, estimated emissions and fuel expenditure."
    )

    total_fuel = df.fuel_flow.sum()

    total_energy = df.energy_consumption.sum()

    # Illustrative factors, to be verified for actual fuel type.
    co2 = total_fuel * 2.68

    fuel_cost = total_fuel * 75

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Energy",
        f"{total_energy:,.2f}"
    )

    c2.metric(
        "Estimated CO₂",
        f"{co2:,.2f}"
    )

    c3.metric(
        "Estimated Fuel Cost",
        f"₹{fuel_cost:,.2f}"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Energy Distribution")

        fig = px.histogram(
            df,
            x="energy_consumption",
            nbins=40,
            color_discrete_sequence=[TEAL],
            title="Energy Consumption Distribution"
        )

        st.plotly_chart(
            chart_style(fig),
            use_container_width=True
        )

    with right:

        st.subheader("Fuel Consumption")

        fig = px.line(
            df.head(500),
            x="timestamp",
            y="fuel_flow",
            color_discrete_sequence=[ORANGE],
            title="Fuel Consumption Trend"
        )

        st.plotly_chart(
            chart_style(fig),
            use_container_width=True
        )

    st.info(
        "CO₂ and fuel-cost figures are illustrative estimates. "
        "Replace the emission factor and fuel price with verified "
        "values for the actual industrial fuel and location."
    )


# =========================================================
# 13. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:18px;
        color:#B9CAD8;
        background:#142A40;
        border-radius:10px;
    ">
        <h4 style="color:#25C6B0 !important;">
            THERMASENSE AI
        </h4>
        AI-Driven Industrial Energy Optimisation & Climate Resilience
        <br>
        <small>Software-first industrial intelligence prototype</small>
    </div>
    """,
    unsafe_allow_html=True
)
