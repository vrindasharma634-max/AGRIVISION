import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from mpl_toolkits.mplot3d import Axes3D
import cv2
import random
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings("ignore")

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AgriVision | Smart Farm Monitor",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CUSTOM CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Playfair+Display:wght@700;800&display=swap');

:root {
    --green-dark:   #1a2e1a;
    --green-mid:    #2d5a27;
    --green-bright: #4caf50;
    --cream:        #f0f4f0;
    --card-bg:      #ffffff;
    --shadow:       0 2px 16px rgba(44,90,39,0.10);
    --radius:       14px;
}

html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; color: #1a2e1a; }
.stApp { background: var(--cream) !important; }
#MainMenu, footer, header { visibility: hidden; }

[data-testid="stSidebar"] {
    background: linear-gradient(170deg,#0f1f0f 0%,#1e4620 50%,#2d5a27 100%) !important;
}
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #ffffff !important;
    border: 1.5px solid #4caf50 !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #1a2e1a !important;
}
[data-testid="stSidebar"] .stRadio label p,
[data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] p {
    color: #ffffff !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
}
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stSlider [data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
}

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"],
.stTextInput > label,
.stNumberInput > label,
.stSelectbox > label,
.stMultiSelect > label,
.stDateInput > label,
.stColorPicker > label,
.stSlider > label,
.stFileUploader > label,
.stCheckbox > label,
.stRadio > label {
    color: #1a2e1a !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    opacity: 1 !important;
}

.stRadio [data-testid="stMarkdownContainer"] p,
.stCheckbox [data-testid="stMarkdownContainer"] p {
    color: #1a2e1a !important;
    font-weight: 500 !important;
    opacity: 1 !important;
}

.card-body p, .card-body li, .card-body strong,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th {
    color: #1a2e1a !important;
    opacity: 1 !important;
}

.stTextInput input, .stNumberInput input {
    background-color: #ffffff !important;
    color: #1a2e1a !important;
    border: 1.5px solid #b8d8b8 !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1.5px solid #b8d8b8 !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] span { color: #1a2e1a !important; }

.stSlider > div > div > div { background: #4caf50 !important; }
[data-testid="stSlider"] [role="slider"] {
    background: #2d5a27 !important;
    border: 2px solid #ffffff !important;
}

[data-testid="stFileUploadDropzone"] {
    background-color: #f4f9f4 !important;
    border: 2px dashed #4caf50 !important;
    border-radius: 10px !important;
}
[data-testid="stFileUploadDropzone"] p,
[data-testid="stFileUploadDropzone"] span,
[data-testid="stFileUploadDropzone"] button {
    color: #1a2e1a !important;
}

details summary,
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #1a2e1a !important;
    font-weight: 600 !important;
}
[data-testid="stExpander"] {
    border: 1px solid #c8ddc8 !important;
    border-radius: 8px !important;
    background: #f9fdf9 !important;
}

.stButton > button {
    background: linear-gradient(90deg,#2d5a27,#4caf50);
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    padding: 9px 20px !important;
    font-size: 0.9rem !important;
    transition: 0.2s;
}
.stButton > button:hover { opacity: 0.85; transform: translateY(-1px); }

.top-banner {
    background: linear-gradient(120deg,#0f1f0f 0%,#1e4620 55%,#4caf50 100%);
    border-radius: var(--radius); padding: 28px 36px; margin-bottom: 22px;
    box-shadow: var(--shadow); position: relative; overflow: hidden;
}
.top-banner::after {
    content:"🌾"; position:absolute; right:36px; top:50%;
    transform:translateY(-50%); font-size:5rem; opacity:0.12;
}
.top-banner h1 {
    font-family:'Playfair Display',serif; color:#ffffff !important;
    font-size:2.2rem; margin:0; line-height:1.1;
}
.top-banner p { color:#b8daba !important; font-size:0.9rem; margin:6px 0 0; }

.kpi-grid { display:flex; gap:14px; margin-bottom:20px; }
.kpi {
    flex:1; background:#fff; border-radius:var(--radius);
    padding:18px 20px; box-shadow:var(--shadow); border-left:5px solid #4caf50;
}
.kpi.blue   { border-left-color:#03a9f4; }
.kpi.orange { border-left-color:#ff7043; }
.kpi.amber  { border-left-color:#ffc107; }
.kpi-label  { font-size:0.72rem; color:#5a7a5a; text-transform:uppercase; letter-spacing:1px; margin-bottom:5px; }
.kpi-value  { font-size:1.9rem; font-weight:800; color:#1a2e1a; line-height:1; }
.kpi-delta  { font-size:0.78rem; font-weight:600; margin-top:4px; }
.kpi-delta.up   { color:#4caf50; }
.kpi-delta.down { color:#f44336; }
.kpi-delta.warn { color:#ff7043; }

.card {
    background:#ffffff; border-radius:var(--radius);
    margin-bottom:20px; box-shadow:var(--shadow);
}
.card-header {
    background:linear-gradient(90deg,#1e4620,#4caf50);
    padding:11px 20px; border-radius:var(--radius) var(--radius) 0 0;
    font-family:'Playfair Display',serif; font-size:1.05rem; font-weight:700;
    color:#ffffff !important; letter-spacing:0.2px;
    display:flex; align-items:center; gap:10px;
}
.card-body { padding:16px 20px 18px 20px; }

.page-title {
    font-family:'Playfair Display',serif; font-size:1.35rem; font-weight:800;
    color:#1a2e1a; margin-bottom:16px; padding-bottom:8px;
    border-bottom:3px solid #4caf50; display:flex; align-items:center; gap:10px;
}

.field-grid { display:grid; grid-template-columns:repeat(5,1fr); gap:8px; padding:4px 0; }
.field-cell {
    border-radius:9px; padding:16px 6px; text-align:center;
    font-size:0.8rem; font-weight:700; color:#fff;
    text-shadow:0 1px 3px rgba(0,0,0,0.4); min-height:68px;
    display:flex; align-items:center; justify-content:center; transition:transform 0.15s;
}
.field-cell:hover { transform:scale(1.04); }
.field-cell.empty {
    background:#e0e8e0 !important; color:#8a9e8a !important;
    text-shadow:none; border:2px dashed #b8ccb8; font-size:1.2rem;
}

.farm-detail {
    padding:10px 12px; margin-bottom:9px;
    border-radius:10px; background:#f4f9f4;
}
.farm-detail-name { font-weight:700; font-size:0.85rem; color:#1a2e1a; }
.farm-detail-sub  { font-size:0.76rem; color:#5a7a5a; }
.farm-detail-val  { font-size:0.78rem; font-weight:700; margin-top:2px; }

.alert-row { padding:7px 0; border-bottom:1px solid #f0f4f0; font-size:0.82rem; color:#2a3a2a; }
.alert-row:last-child { border-bottom:none; }

[data-baseweb="tab-list"] { background:transparent !important; gap:5px; }
[data-baseweb="tab"] {
    background:#deeede !important; border-radius:8px !important;
    color:#1a2e1a !important; font-weight:600 !important; font-size:0.83rem !important;
}
[aria-selected="true"][data-baseweb="tab"] { background:#4caf50 !important; color:#fff !important; }
</style>
""", unsafe_allow_html=True)


# ─── LOAD DATASET ───────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    try:
        xls = pd.ExcelFile("agrivision_dataset.xlsx")
        df_farms   = pd.read_excel(xls, "Farm Master")
        df_sensors = pd.read_excel(xls, "Daily Sensors")
        df_yield   = pd.read_excel(xls, "Yield Data")
        df_soil    = pd.read_excel(xls, "Soil Tests")
        df_alerts  = pd.read_excel(xls, "Alerts")
        df_sensors["Date"] = pd.to_datetime(df_sensors["Date"])
        df_alerts["Date"]  = pd.to_datetime(df_alerts["Date"])
        return df_farms, df_sensors, df_yield, df_soil, df_alerts, True
    except Exception:
        return None, None, None, None, None, False

df_farms, df_sensors, df_yield, df_soil, df_alerts, DATA_LOADED = load_data()

# ─── FALLBACK STATIC DATA (if xlsx not present) ─────────────────────────────────
CROPS  = ["Wheat","Rice","Maize","Sugarcane","Cotton","Soybean","Barley"]
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

if DATA_LOADED:
    FARMS = {
        row["Farm Name"]: {
            "area":   row["Area (ha)"],
            "crop":   row["Primary Crop"],
            "health": row["Health Score (%)"],
            "lat":    row["Latitude"],
            "lon":    row["Longitude"],
            "soil":   row["Soil Type"],
            "irr":    row["Irrigation Type"],
            "owner":  row["Owner"],
            "yield":  row["Est. Yield (t/ha)"],
        }
        for _, row in df_farms.iterrows()
    }
else:
    FARMS = {
        "Farm A – North Block": {"area":120,"crop":"Wheat",    "health":88,"lat":28.72,"lon":77.10,"soil":"Loamy","irr":"Drip","owner":"Rajesh Kumar","yield":5.2},
        "Farm B – East Field":  {"area":85, "crop":"Rice",     "health":74,"lat":28.65,"lon":77.22,"soil":"Clayey","irr":"Flood","owner":"Priya Singh","yield":4.1},
        "Farm C – South Plot":  {"area":200,"crop":"Maize",    "health":92,"lat":28.58,"lon":77.08,"soil":"Sandy Loam","irr":"Sprinkler","owner":"Amitabh Verma","yield":6.8},
        "Farm D – West Zone":   {"area":60, "crop":"Sugarcane","health":61,"lat":28.70,"lon":76.95,"soil":"Black Cotton","irr":"Drip","owner":"Sunita Patel","yield":3.9},
        "Farm E – Central":     {"area":150,"crop":"Cotton",   "health":80,"lat":28.63,"lon":77.15,"soil":"Red Laterite","irr":"Sprinkler","owner":"Rohit Sharma","yield":5.5},
    }

np.random.seed(42)

def gen_dates(n):
    base = datetime.today() - timedelta(days=n)
    return [base + timedelta(days=i) for i in range(n)]

def health_color(h):
    if h >= 85: return "#4caf50"
    if h >= 70: return "#8bc34a"
    if h >= 55: return "#ffc107"
    return "#f44336"


# ─── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌱 AgriVision")
    if DATA_LOADED:
        st.markdown('<div style="background:#1a4a1a;border-radius:8px;padding:6px 12px;font-size:0.75rem;color:#90ee90;margin-bottom:8px">✅ Dataset Loaded (450 records)</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background:#4a1a1a;border-radius:8px;padding:6px 12px;font-size:0.75rem;color:#ffaaaa;margin-bottom:8px">⚠️ Place agrivision_dataset.xlsx in app folder</div>', unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("Navigate", [
        "🏠 Dashboard", "📊 Crop Analytics", "🗺️ Farm Map",
        "🖼️ Image Processing", "📋 Dataset Explorer", "🌐 Web App Demo", "📡 Satellite View",
    ], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### 🎛️ Filters")
    selected_farm = st.selectbox("Select Farm", list(FARMS.keys()))
    selected_crop = st.selectbox("Crop Type", CROPS)
    date_range    = st.slider("Days of Data", 7, 90, 30)
    st.markdown("---")
    st.markdown("<div style='font-size:0.73rem;color:#a8d8a8;text-align:center;opacity:1'>AgriVision v2.0 · Smart Farming<br>Python + Streamlit + OpenCV</div>", unsafe_allow_html=True)

farm_data = FARMS[selected_farm]

# ─── TOP BANNER ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="top-banner">
  <div>
    <h1>🌾 AgriVision Monitor</h1>
    <p>Smart Agriculture Intelligence Dashboard &nbsp;|&nbsp; {selected_farm} &nbsp;|&nbsp; {datetime.now().strftime("%d %B %Y")}</p>
  </div>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  DASHBOARD
# ════════════════════════════════════════════════════════════════════════════════
if page == "🏠 Dashboard":

    # Pull live stats from dataset if available
    if DATA_LOADED:
        farm_id_map = {row["Farm Name"]: row["Farm ID"] for _, row in df_farms.iterrows()}
        fid = farm_id_map.get(selected_farm, "FA001")
        farm_sensors = df_sensors[df_sensors["Farm ID"] == fid].sort_values("Date").tail(date_range)
        soil_val  = round(farm_sensors["Soil Moisture (%)"].mean(), 1) if not farm_sensors.empty else 50
        temp_val  = round(farm_sensors["Temperature (°C)"].mean(), 1) if not farm_sensors.empty else 28.0
        yield_val = farm_data["yield"]
    else:
        soil_val  = random.randint(38, 65)
        temp_val  = round(random.uniform(22, 34), 1)
        yield_val = round(random.uniform(3.2, 6.8), 2)

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi">
        <div class="kpi-label">🌿 Crop Health</div>
        <div class="kpi-value">{farm_data['health']}%</div>
        <div class="kpi-delta up">↑ +3% this week</div>
      </div>
      <div class="kpi blue">
        <div class="kpi-label">💧 Soil Moisture</div>
        <div class="kpi-value">{soil_val}%</div>
        <div class="kpi-delta down">↓ from dataset avg</div>
      </div>
      <div class="kpi orange">
        <div class="kpi-label">🌡️ Temperature</div>
        <div class="kpi-value">{temp_val}°C</div>
        <div class="kpi-delta warn">↑ dataset avg</div>
      </div>
      <div class="kpi amber">
        <div class="kpi-label">🌾 Est. Yield</div>
        <div class="kpi-value">{yield_val} t/ha</div>
        <div class="kpi-delta up">↑ +0.4 vs last season</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([2, 1])

    with left:
        st.markdown('<div class="card"><div class="card-header">📈 Health & Moisture Trend</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED and not farm_sensors.empty:
            dates_plot     = farm_sensors["Date"].tolist()
            health_ts      = farm_sensors["Crop Health (%)"].tolist()
            moisture_ts    = farm_sensors["Soil Moisture (%)"].tolist()
        else:
            dates_plot  = gen_dates(date_range)
            health_ts   = np.clip(farm_data["health"] + np.cumsum(np.random.randn(date_range) * 0.8), 50, 100)
            moisture_ts = np.clip(50 + np.cumsum(np.random.randn(date_range) * 1.2), 20, 80)

        fig, ax = plt.subplots(figsize=(9, 3.4)); fig.patch.set_facecolor("#fff"); ax.set_facecolor("#f4f9f4")
        ax.plot(dates_plot, health_ts,   color="#4caf50", linewidth=2.4, label="Crop Health %")
        ax.fill_between(dates_plot, health_ts, alpha=0.13, color="#4caf50")
        ax.plot(dates_plot, moisture_ts, color="#03a9f4", linewidth=2.2, linestyle="--", label="Soil Moisture %")
        ax.legend(fontsize=9, framealpha=0); ax.set_xlabel("Date", fontsize=9)
        ax.tick_params(labelsize=8); ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y", alpha=0.3)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card"><div class="card-header">🏡 Farm Health Overview</div><div class="card-body">', unsafe_allow_html=True)
        names   = list(FARMS.keys())
        healths = [FARMS[f]["health"] for f in names]
        colors  = [health_color(h) for h in healths]
        fig2, ax2 = plt.subplots(figsize=(4, 3.4)); fig2.patch.set_facecolor("#fff")
        wedges, texts, autotexts = ax2.pie(
            healths, labels=[n.split("–")[0].strip() for n in names],
            autopct="%1.0f%%", colors=colors, startangle=90,
            wedgeprops={"edgecolor":"white","linewidth":2}, pctdistance=0.8
        )
        for t in texts: t.set_fontsize(8)
        for at in autotexts: at.set_fontsize(7); at.set_color("white"); at.set_fontweight("bold")
        ax2.set_title("Health %", fontsize=10, color="#1a2e1a")
        st.pyplot(fig2, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    w1, w2, w3 = st.columns(3)
    with w1:
        st.markdown('<div class="card"><div class="card-header">🌦️ 7-Day Rainfall Forecast</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED and not farm_sensors.empty:
            rain = farm_sensors["Rainfall (mm)"].tail(7).tolist()
            days_lbl = [d.strftime("%a") for d in farm_sensors["Date"].tail(7)]
        else:
            rain = np.random.uniform(0, 25, 7)
            days_lbl = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        fig3, ax3 = plt.subplots(figsize=(4, 2.5)); fig3.patch.set_facecolor("#fff"); ax3.set_facecolor("#f4f9f4")
        ax3.bar(days_lbl, rain, color=["#03a9f4" if r > 10 else "#b3e5fc" for r in rain], edgecolor="white", width=0.6)
        ax3.set_ylabel("mm", fontsize=8); ax3.tick_params(labelsize=8)
        ax3.spines[["top","right","left"]].set_visible(False); ax3.grid(axis="y", alpha=0.3)
        st.pyplot(fig3, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with w2:
        st.markdown('<div class="card"><div class="card-header">🌡️ Temperature Range</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED and not farm_sensors.empty:
            t_data = farm_sensors["Temperature (°C)"].tail(7).tolist()
            days7  = [d.strftime("%a") for d in farm_sensors["Date"].tail(7)]
            tmin   = [t - random.uniform(3, 6) for t in t_data]
            tmax   = t_data
        else:
            days7 = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
            tmin = np.random.uniform(18, 24, 7); tmax = tmin + np.random.uniform(6, 12, 7)
        fig4, ax4 = plt.subplots(figsize=(4, 2.5)); fig4.patch.set_facecolor("#fff"); ax4.set_facecolor("#f4f9f4")
        ax4.fill_between(days7, tmin, tmax, alpha=0.25, color="#ff7043")
        ax4.plot(days7, tmax, color="#f44336", linewidth=2, label="Max")
        ax4.plot(days7, tmin, color="#2196f3", linewidth=2, label="Min")
        ax4.legend(fontsize=8, framealpha=0); ax4.tick_params(labelsize=8)
        ax4.spines[["top","right"]].set_visible(False); ax4.grid(axis="y", alpha=0.3)
        st.pyplot(fig4, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with w3:
        st.markdown('<div class="card"><div class="card-header">⚠️ Active Alerts</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED:
            sev_icon = {"Critical":"🔴","High":"🟠","Medium":"🟡","Low":"🔵","Info":"🟢"}
            recent = df_alerts.sort_values("Date", ascending=False).head(5)
            for _, row in recent.iterrows():
                icon = sev_icon.get(row["Severity"], "⚪")
                st.markdown(f'<div class="alert-row">{icon} &nbsp;{row["Alert Type"]} – {row["Farm ID"]}</div>', unsafe_allow_html=True)
        else:
            for icon, msg in [("🔴","Pest risk detected – Farm D"),("🟡","Low moisture – Farm B"),
                               ("🟢","Optimal conditions – Farm C"),("🔵","Irrigation scheduled – Farm A"),
                               ("🟡","Wind speed high – Farm E")]:
                st.markdown(f'<div class="alert-row">{icon} &nbsp;{msg}</div>', unsafe_allow_html=True)
        st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  CROP ANALYTICS
# ════════════════════════════════════════════════════════════════════════════════
elif page == "📊 Crop Analytics":
    st.markdown('<div class="page-title">📊 Crop Analytics — 3D Visualizations</div>', unsafe_allow_html=True)
    tab1, tab2, tab3, tab4 = st.tabs(["3D Bar Chart","3D Histogram","Yield Heatmap","Seasonal Radar"])

    with tab1:
        st.markdown('<div class="card"><div class="card-header">🌐 3D Crop Yield by Farm</div><div class="card-body">', unsafe_allow_html=True)
        fig = plt.figure(figsize=(11, 6)); fig.patch.set_facecolor("#fff")
        ax  = fig.add_subplot(111, projection="3d"); ax.set_facecolor("#f4f9f4")
        palette = ["#4caf50","#8bc34a","#ffc107","#03a9f4","#ff7043"]
        xpos, ypos, zpos, dx, dy, dz, clrs = [], [], [], [], [], [], []

        if DATA_LOADED:
            for i, (idx, row) in enumerate(df_yield.iterrows()):
                farm_id = row["Farm ID"]
                yval = float(row["Yield (t/ha)"])
                xpos.append(i); ypos.append(0); zpos.append(0)
                dx.append(0.6); dy.append(0.6); dz.append(yval); clrs.append(palette[i % len(palette)])
        else:
            for i in range(5):
                xpos.append(i); ypos.append(0); zpos.append(0)
                dx.append(0.6); dy.append(0.6); dz.append(round(random.uniform(2.0, 7.5), 2)); clrs.append(palette[i])

        ax.bar3d(xpos, ypos, zpos, dx, dy, dz, color=clrs, alpha=0.85, shade=True)
        farm_labels = [name.split("–")[0].strip() for name in list(FARMS.keys())][:5]
        ax.set_xticks(np.arange(5) + 0.3); ax.set_xticklabels(farm_labels, fontsize=8, rotation=15)
        ax.set_yticks([0.3]); ax.set_yticklabels(["Yield"], fontsize=8)
        ax.set_zlabel("Yield (t/ha)", fontsize=9)
        ax.set_title("3D Crop Yield Comparison", fontsize=12, fontweight="bold", color="#1a2e1a")
        ax.view_init(elev=25, azim=225)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="card"><div class="card-header">📉 3D Soil Moisture Distribution</div><div class="card-body">', unsafe_allow_html=True)
        fig2 = plt.figure(figsize=(11, 6)); fig2.patch.set_facecolor("#fff")
        ax2  = fig2.add_subplot(111, projection="3d"); ax2.set_facecolor("#f4f9f4")
        farm_ids_list = ["FA001","FA002","FA003","FA004","FA005"]
        for i, (fid, clr) in enumerate(zip(farm_ids_list, ["#4caf50","#03a9f4","#ffc107","#ff7043","#9c27b0"])):
            if DATA_LOADED:
                data = df_sensors[df_sensors["Farm ID"] == fid]["Soil Moisture (%)"].dropna().values
            else:
                data = np.random.normal(loc=random.uniform(40, 70), scale=8, size=200)
            hist, bins = np.histogram(data, bins=10, range=(20, 90))
            xs = (bins[:-1] + bins[1:]) / 2
            ax2.bar(xs, hist, zs=i, zdir="y", width=6, color=clr, alpha=0.7, edgecolor="white")
        ax2.set_yticks(range(5)); ax2.set_yticklabels(["Farm A", "Farm B", "Farm C", "Farm D", "Farm E"], fontsize=8)
        ax2.set_xlabel("Moisture %", fontsize=9); ax2.set_zlabel("Count", fontsize=9)
        ax2.set_title("3D Soil Moisture Histogram", fontsize=12, fontweight="bold", color="#1a2e1a"); ax2.view_init(elev=30, azim=250)
        st.pyplot(fig2, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="card"><div class="card-header">📊 Farm Yield Comparison</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED:
            farm_yields = df_yield[["Farm ID", "Yield (t/ha)"]].copy()
            dm = farm_yields["Yield (t/ha)"].values.reshape(-1, 1)
            row_labels = farm_yields["Farm ID"].tolist()
        else:
            dm = np.array([[5.2], [4.1], [6.8], [3.9], [5.5]])
            row_labels = ["FA001", "FA002", "FA003", "FA004", "FA005"]
        
        fig3, ax3 = plt.subplots(figsize=(10, 4)); fig3.patch.set_facecolor("#fff")
        im = ax3.imshow(dm, cmap="YlGn", aspect="auto")
        ax3.set_xticks([0]); ax3.set_xticklabels(["Yield (t/ha)"], fontsize=9)
        ax3.set_yticks(range(len(row_labels))); ax3.set_yticklabels(row_labels, fontsize=9)
        for i in range(len(row_labels)):
            for j in range(1):
                ax3.text(j, i, f"{dm[i,j]:.1f}", ha="center", va="center", fontsize=9, color="#1a2e1a", fontweight="bold")
        plt.colorbar(im, ax=ax3, label="Yield (t/ha)")
        ax3.set_title("Farm Yield Comparison", fontsize=12, fontweight="bold")
        st.pyplot(fig3, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with tab4:
        st.markdown('<div class="card"><div class="card-header">🌀 Seasonal Crop Growth Radar</div><div class="card-body">', unsafe_allow_html=True)
        cats   = ["Germination","Growth","Flowering","Maturity","Harvest","Storage"]
        N      = len(cats)
        angles = [n / float(N) * 2 * np.pi for n in range(N)]; angles += angles[:1]
        fig4, ax4 = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True)); fig4.patch.set_facecolor("#fff")
        for fname, clr in zip(list(FARMS.keys())[:5], ["#4caf50","#03a9f4","#ffc107","#f44336","#9c27b0"]):
            vals = [random.uniform(50, 100) for _ in range(N)]; vals += vals[:1]
            ax4.plot(angles, vals, linewidth=2, color=clr, label=fname.split("–")[0].strip())
            ax4.fill(angles, vals, alpha=0.08, color=clr)
        ax4.set_xticks(angles[:-1]); ax4.set_xticklabels(cats, fontsize=9); ax4.set_ylim(0, 100)
        ax4.legend(loc="upper right", bbox_to_anchor=(1.35, 1.1), fontsize=8)
        ax4.set_title("Farm Stage Score Radar", fontsize=12, fontweight="bold", color="#1a2e1a", pad=20)
        st.pyplot(fig4, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  FARM MAP
# ════════════════════════════════════════════════════════════════════════════════
elif page == "🗺️ Farm Map":
    st.markdown('<div class="page-title">🗺️ Farm Location & Field Map</div>', unsafe_allow_html=True)

    map_col, info_col = st.columns([3, 1])
    with map_col:
        st.markdown('<div class="card"><div class="card-header">📍 Farm Locations – Scatter Map</div><div class="card-body">', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(10, 6)); fig.patch.set_facecolor("#fff"); ax.set_facecolor("#e8f5e9")
        for name, info in FARMS.items():
            clr = health_color(info["health"])
            ax.scatter(info["lon"], info["lat"], s=info["area"] * 1.8, color=clr, alpha=0.65, edgecolors="white", linewidths=2, zorder=3)
            ax.annotate(
                f"  {name.split('–')[0].strip()}\n  {info['crop']} | {info['health']}%",
                (info["lon"], info["lat"]), fontsize=8, color="#1a2e1a",
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=clr, alpha=0.88)
            )
        ax.grid(True, linestyle="--", alpha=0.4, color="#a5d6a7")
        ax.set_xlabel("Longitude", fontsize=9); ax.set_ylabel("Latitude", fontsize=9)
        ax.set_title("Farm Location Map (NCR Region)", fontsize=12, fontweight="bold", color="#1a2e1a")
        patches = [mpatches.Patch(color=c, label=l) for c, l in
                   [("#4caf50","Excellent (≥85%)"),("#8bc34a","Good (70-84%)"),("#ffc107","Fair (55-69%)"),("#f44336","Poor (<55%)")]]
        ax.legend(handles=patches, loc="lower right", fontsize=8, title="Health", title_fontsize=8)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with info_col:
        st.markdown('<div class="card"><div class="card-header">🏡 Farm Details</div><div class="card-body">', unsafe_allow_html=True)
        for name, info in FARMS.items():
            hc = health_color(info["health"])
            st.markdown(f"""
            <div class="farm-detail" style="border-left:4px solid {hc}">
              <div class="farm-detail-name">{name.split('–')[0].strip()}</div>
              <div class="farm-detail-sub">🌾 {info['crop']} &nbsp;|&nbsp; 📐 {info['area']} ha</div>
              <div class="farm-detail-sub">💧 {info.get('irr','N/A')} &nbsp;|&nbsp; 🧱 {info.get('soil','N/A')}</div>
              <div class="farm-detail-val" style="color:{hc}">Health: {info['health']}%</div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><div class="card-header">🟩 Field Block Grid – Visual Layout</div><div class="card-body">', unsafe_allow_html=True)
    crop_colors = {
        "Wheat":"#8d6e63","Rice":"#4caf50","Maize":"#f9a825",
        "Sugarcane":"#43a047","Cotton":"#546e7a","Soybean":"#7cb342",
    }
    field_grid = [
        ["Wheat","Wheat","Rice","Rice",""],
        ["Wheat","Maize","Rice","Cotton","Cotton"],
        ["Maize","Maize","Sugarcane","Cotton",""],
        ["Soybean","Soybean","Sugarcane","Sugarcane","Cotton"],
        ["","Soybean","Soybean","",""],
    ]
    html = '<div class="field-grid">'
    for row in field_grid:
        for cell in row:
            if not cell:
                html += '<div class="field-cell empty">—</div>'
            else:
                bg = crop_colors.get(cell, "#78909c")
                html += f'<div class="field-cell" style="background:{bg}">{cell}</div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)
    st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  IMAGE PROCESSING
# ════════════════════════════════════════════════════════════════════════════════
elif page == "🖼️ Image Processing":
    st.markdown('<div class="page-title">🖼️ Crop Image Analysis — OpenCV Pipeline</div>', unsafe_allow_html=True)

    ctrl, disp = st.columns([1, 2])
    with ctrl:
        st.markdown('<div class="card"><div class="card-header">⚙️ Controls</div><div class="card-body">', unsafe_allow_html=True)
        uploaded  = st.file_uploader("Upload Crop Image", type=["jpg","jpeg","png"])
        operation = st.selectbox("Enhancement", [
            "Original","Grayscale","Gaussian Blur","Edge Detection (Canny)",
            "Histogram Equalization","Threshold (Otsu)","Erosion","Dilation",
            "NDVI Simulation","Color Segmentation","Sharpen","Emboss"
        ])
        blur_k = st.slider("Kernel Size", 1, 15, 5, step=2) if "Blur" in operation else 5
        st.markdown('</div></div>', unsafe_allow_html=True)

    if uploaded:
        file_bytes = np.asarray(bytearray(uploaded.read()), dtype=np.uint8)
        img_rgb    = cv2.cvtColor(cv2.imdecode(file_bytes, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    else:
        img_rgb = np.zeros((300, 400, 3), dtype=np.uint8)
        img_rgb[:80, :] = [135, 206, 235]
        for row in range(80, 300, 20):
            img_rgb[row:row+20, :] = [34, 139, 34] if (row // 20) % 2 == 0 else [85, 170, 50]
        noise   = np.random.randint(-20, 20, img_rgb.shape, dtype=np.int16)
        img_rgb = np.clip(img_rgb.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    img_bgr  = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
    img_proc = img_rgb.copy()

    if   operation == "Grayscale":             g = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY); img_proc = cv2.cvtColor(g, cv2.COLOR_GRAY2RGB)
    elif operation == "Gaussian Blur":         k = blur_k if blur_k % 2 == 1 else blur_k + 1; img_proc = cv2.cvtColor(cv2.GaussianBlur(img_bgr, (k, k), 0), cv2.COLOR_BGR2RGB)
    elif operation == "Edge Detection (Canny)":g = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY); img_proc = cv2.cvtColor(cv2.Canny(g, 50, 150), cv2.COLOR_GRAY2RGB)
    elif operation == "Histogram Equalization":ycr = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2YCrCb); ycr[:,:,0] = cv2.equalizeHist(ycr[:,:,0]); img_proc = cv2.cvtColor(cv2.cvtColor(ycr, cv2.COLOR_YCrCb2BGR), cv2.COLOR_BGR2RGB)
    elif operation == "Threshold (Otsu)":      g = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY); _, t = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU); img_proc = cv2.cvtColor(t, cv2.COLOR_GRAY2RGB)
    elif operation == "Erosion":               img_proc = cv2.cvtColor(cv2.erode(img_bgr, np.ones((5, 5), np.uint8)), cv2.COLOR_BGR2RGB)
    elif operation == "Dilation":              img_proc = cv2.cvtColor(cv2.dilate(img_bgr, np.ones((5, 5), np.uint8)), cv2.COLOR_BGR2RGB)
    elif operation == "NDVI Simulation":
        r = img_rgb[:,:,0].astype(float); nir = img_rgb[:,:,1].astype(float) * 1.3
        ndvi = np.clip((nir - r) / (nir + r + 1e-5), -1, 1); nn = ((ndvi + 1) / 2 * 255).astype(np.uint8)
        img_proc = cv2.cvtColor(cv2.applyColorMap(nn, cv2.COLORMAP_RdYlGn), cv2.COLOR_BGR2RGB)
    elif operation == "Color Segmentation":
        hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV); mask = cv2.inRange(hsv, np.array([35,40,40]), np.array([85,255,255]))
        img_proc = cv2.cvtColor(cv2.bitwise_and(img_bgr, img_bgr, mask=mask), cv2.COLOR_BGR2RGB)
    elif operation == "Sharpen":               img_proc = cv2.cvtColor(cv2.filter2D(img_bgr, -1, np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])), cv2.COLOR_BGR2RGB)
    elif operation == "Emboss":                img_proc = cv2.cvtColor(cv2.filter2D(img_bgr, -1, np.array([[-2,-1,0],[-1,1,1],[0,1,2]])), cv2.COLOR_BGR2RGB)

    with disp:
        st.markdown('<div class="card"><div class="card-header">🖼️ Before / After Comparison</div><div class="card-body">', unsafe_allow_html=True)
        fig, axes = plt.subplots(1, 2, figsize=(10, 4)); fig.patch.set_facecolor("#fff")
        for ax_, im_, t_ in zip(axes, [img_rgb, img_proc], ["Original", operation]):
            ax_.imshow(im_); ax_.set_title(t_, fontsize=11, fontweight="bold", color="#1a2e1a"); ax_.axis("off")
        plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><div class="card-header">📊 RGB Histogram Analysis</div><div class="card-body">', unsafe_allow_html=True)
    figh, axh = plt.subplots(figsize=(12, 2.5)); figh.patch.set_facecolor("#fff"); axh.set_facecolor("#f4f9f4")
    for ch, clr in zip(range(3), ["red","green","blue"]):
        hist = cv2.calcHist([img_proc], [ch], None, [256], [0, 256])
        axh.plot(hist, color=clr, linewidth=1.5, alpha=0.8, label=clr.capitalize())
    axh.legend(fontsize=9, framealpha=0); axh.set_xlabel("Pixel Intensity", fontsize=9)
    axh.set_ylabel("Count", fontsize=9); axh.spines[["top","right"]].set_visible(False); axh.grid(axis="y", alpha=0.3)
    st.pyplot(figh, use_container_width=True); plt.close()
    st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  DATASET EXPLORER  (NEW PAGE)
# ════════════════════════════════════════════════════════════════════════════════
elif page == "📋 Dataset Explorer":
    st.markdown('<div class="page-title">📋 Dataset Explorer — agrivision_dataset.xlsx</div>', unsafe_allow_html=True)

    if not DATA_LOADED:
        st.warning("⚠️ Dataset not found. Place `agrivision_dataset.xlsx` in the same folder as the app, then restart.")
    else:
        ds_tab1, ds_tab2, ds_tab3, ds_tab4, ds_tab5 = st.tabs([
            "🏡 Farm Master","📡 Sensor Readings","🌱 Yield Data","🧪 Soil Tests","⚠️ Alerts"
        ])

        with ds_tab1:
            st.markdown('<div class="card"><div class="card-header">🏡 Farm Master Data</div><div class="card-body">', unsafe_allow_html=True)
            st.dataframe(df_farms, use_container_width=True)
            st.markdown('</div></div>', unsafe_allow_html=True)

        with ds_tab2:
            st.markdown('<div class="card"><div class="card-header">📡 Daily Sensor Readings</div><div class="card-body">', unsafe_allow_html=True)
            filt_farm = st.selectbox("Filter by Farm ID", ["All"] + df_sensors["Farm ID"].unique().tolist())
            disp_df   = df_sensors if filt_farm == "All" else df_sensors[df_sensors["Farm ID"] == filt_farm]
            st.dataframe(disp_df.tail(60), use_container_width=True, height=320)
            st.caption(f"Showing last 60 of {len(disp_df)} rows")

            # Sensor trend chart
            farm_ids_list = ["FA001","FB002","FC003","FD004","FE005"]
            col_pick = st.selectbox("Plot Metric", ["Soil Moisture (%)","Temperature (°C)","Crop Health (%)","NDVI","Rainfall (mm)"])
            figS, axS = plt.subplots(figsize=(12, 3)); figS.patch.set_facecolor("#fff"); axS.set_facecolor("#f4f9f4")
            palette_s = ["#4caf50","#03a9f4","#ffc107","#f44336","#9c27b0"]
            for fid, clr in zip(farm_ids_list, palette_s):
                sub = df_sensors[df_sensors["Farm ID"] == fid].sort_values("Date")
                axS.plot(sub["Date"], sub[col_pick], color=clr, linewidth=1.5, label=fid, alpha=0.85)
            axS.set_ylabel(col_pick, fontsize=9); axS.tick_params(labelsize=8)
            axS.legend(fontsize=8, framealpha=0); axS.spines[["top","right"]].set_visible(False); axS.grid(axis="y", alpha=0.3)
            axS.set_title(f"{col_pick} — All Farms (90 days)", fontsize=11, fontweight="bold", color="#1a2e1a")
            st.pyplot(figS, use_container_width=True); plt.close()
            st.markdown('</div></div>', unsafe_allow_html=True)

        with ds_tab3:
            st.markdown('<div class="card"><div class="card-header">📊 Farm Yield Data</div><div class="card-body">', unsafe_allow_html=True)
            st.dataframe(df_yield, use_container_width=True, height=300)
            # Yield bar chart
            farm_yield_avg = df_yield[["Farm ID", "Yield (t/ha)"]].sort_values("Yield (t/ha)", ascending=False)
            figY, axY = plt.subplots(figsize=(8, 3)); figY.patch.set_facecolor("#fff"); axY.set_facecolor("#f4f9f4")
            axY.bar(range(len(farm_yield_avg)), farm_yield_avg["Yield (t/ha)"].values, color=["#4caf50","#8bc34a","#ffc107","#03a9f4","#ff7043"], edgecolor="white")
            axY.set_xticks(range(len(farm_yield_avg)))
            axY.set_xticklabels(farm_yield_avg["Farm ID"].values, fontsize=8, rotation=45)
            axY.set_ylabel("Yield (t/ha)", fontsize=9); axY.tick_params(labelsize=8)
            axY.spines[["top","right"]].set_visible(False); axY.grid(axis="y", alpha=0.3)
            axY.set_title("Yield by Farm", fontsize=11, fontweight="bold", color="#1a2e1a")
            st.pyplot(figY, use_container_width=True); plt.close()
            st.markdown('</div></div>', unsafe_allow_html=True)

        with ds_tab4:
            st.markdown('<div class="card"><div class="card-header">🧪 Soil Test Results</div><div class="card-body">', unsafe_allow_html=True)
            st.dataframe(df_soil, use_container_width=True, height=280)
            # pH distribution
            figSo, axSo = plt.subplots(figsize=(8, 2.8)); figSo.patch.set_facecolor("#fff"); axSo.set_facecolor("#f4f9f4")
            for fid, clr in zip(["FA001","FB002","FC003","FD004","FE005"], ["#4caf50","#03a9f4","#ffc107","#f44336","#9c27b0"]):
                sub = df_soil[df_soil["Farm ID"] == fid]
                axSo.plot(sub["Test Date"], sub["pH"], marker="o", color=clr, linewidth=2, label=fid, markersize=5)
            axSo.axhline(7.0, color="#888", linestyle="--", linewidth=1, label="Neutral pH 7.0")
            axSo.set_ylabel("Soil pH", fontsize=9); axSo.tick_params(labelsize=8)
            axSo.legend(fontsize=8, framealpha=0); axSo.spines[["top","right"]].set_visible(False); axSo.grid(axis="y", alpha=0.3)
            axSo.set_title("Soil pH Trend by Farm", fontsize=11, fontweight="bold", color="#1a2e1a")
            st.pyplot(figSo, use_container_width=True); plt.close()
            st.markdown('</div></div>', unsafe_allow_html=True)

        with ds_tab5:
            st.markdown('<div class="card"><div class="card-header">⚠️ Alerts & Events Log</div><div class="card-body">', unsafe_allow_html=True)
            sev_filter = st.multiselect("Filter by Severity", df_alerts["Severity"].unique().tolist(), default=df_alerts["Severity"].unique().tolist())
            disp_al    = df_alerts[df_alerts["Severity"].isin(sev_filter)]
            st.dataframe(disp_al.sort_values("Date", ascending=False), use_container_width=True, height=260)
            # Alert type breakdown
            figAl, axAl = plt.subplots(figsize=(8, 2.8)); figAl.patch.set_facecolor("#fff"); axAl.set_facecolor("#f4f9f4")
            alert_counts = disp_al["Alert Type"].value_counts()
            axAl.barh(alert_counts.index, alert_counts.values, color="#4caf50", edgecolor="white", alpha=0.85)
            axAl.set_xlabel("Count", fontsize=9); axAl.tick_params(labelsize=8)
            axAl.spines[["top","right"]].set_visible(False); axAl.grid(axis="x", alpha=0.3)
            axAl.set_title("Alert Frequency by Type", fontsize=11, fontweight="bold", color="#1a2e1a")
            st.pyplot(figAl, use_container_width=True); plt.close()
            st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  WEB APP DEMO
# ════════════════════════════════════════════════════════════════════════════════
elif page == "🌐 Web App Demo":
    st.markdown('<div class="page-title">🌐 Streamlit Elements Showcase — Unit 2</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card"><div class="card-header">🎛️ Input Widgets</div><div class="card-body">', unsafe_allow_html=True)
        st.text_input("🌾 Farm Name", placeholder="e.g. Green Acres Farm")
        st.number_input("📐 Area (hectares)", min_value=1, max_value=1000, value=100)
        st.selectbox("🌱 Primary Crop", CROPS)
        st.multiselect("🧪 Soil Tests", ["NPK","pH","Moisture","Organic Matter","Salinity"])
        st.date_input("📅 Sowing Date")
        st.color_picker("🎨 Zone Color", "#4caf50")
        st.markdown('</div></div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="card"><div class="card-header">🔘 Controls & Layout</div><div class="card-body">', unsafe_allow_html=True)
        st.slider("💧 Irrigation Level (%)", 0, 100, 60)
        st.slider("🌡️ Target Temperature (°C)", 10, 45, 28)
        st.checkbox("☀️ Enable Solar Irrigation Pump")
        st.checkbox("📲 SMS Alerts Enabled", value=True)
        st.radio("📡 Monitoring Mode", ["Manual","Semi-Auto","Full-Auto"])
        with st.expander("📋 Advanced Settings"):
            st.toggle("Enable Drone Surveillance")
            st.toggle("Use Satellite Data")
            st.number_input("Polling Interval (min)", 5, 60, 15)
        if st.button("💾 Save Configuration"):
            st.success("✅ Configuration saved!")
        st.markdown('</div></div>', unsafe_allow_html=True)

    md_col, df_col = st.columns(2)
    with md_col:
        st.markdown('<div class="card"><div class="card-header">📝 Markdown Display</div><div class="card-body">', unsafe_allow_html=True)
        st.markdown("""
**AgriVision Markdown Demo:**

> _"Smart farming is the future of agriculture"_

- ✅ Real-time monitoring
- 📊 Data-driven decisions
- 🌍 Sustainable practices

| Nutrient | Level | Status |
|----------|-------|--------|
| Nitrogen | 42 ppm | 🟢 Good |
| Phosphorus | 18 ppm | 🟡 Low |
| Potassium | 85 ppm | 🟢 Good |
| pH | 6.8 | 🟢 Optimal |
        """)
        st.markdown('</div></div>', unsafe_allow_html=True)

    with df_col:
        st.markdown('<div class="card"><div class="card-header">📋 Farm Data Table</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED:
            show_df = df_farms[["Farm Name","Primary Crop","Area (ha)","Health Score (%)","Est. Yield (t/ha)","Soil Type","Irrigation Type"]]
            st.dataframe(show_df, use_container_width=True, height=230)
        else:
            df = pd.DataFrame({
                "Farm": list(FARMS.keys()),
                "Crop": [v["crop"] for v in FARMS.values()],
                "Area (ha)": [v["area"] for v in FARMS.values()],
                "Health %": [v["health"] for v in FARMS.values()],
                "Yield Est.": [f"{random.uniform(3,7):.1f} t/ha" for _ in FARMS],
            })
            st.dataframe(df, use_container_width=True, height=230)
        st.markdown('</div></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
#  SATELLITE VIEW
# ════════════════════════════════════════════════════════════════════════════════
elif page == "📡 Satellite View":
    st.markdown('<div class="page-title">📡 Satellite Data & NDVI Analysis</div>', unsafe_allow_html=True)

    s1, s2 = st.columns(2)
    with s1:
        st.markdown('<div class="card"><div class="card-header">🛰️ Simulated NDVI Map</div><div class="card-body">', unsafe_allow_html=True)
        np.random.seed(7)
        ndvi_map = np.random.uniform(-0.1, 0.9, (100, 120))
        ndvi_map[10:40, 10:50]  = np.random.uniform(0.6, 0.9, (30, 40))
        ndvi_map[50:80, 60:110] = np.random.uniform(0.4, 0.7, (30, 50))
        ndvi_map[20:60, 70:100] = np.random.uniform(0.7, 0.95, (40, 30))
        fig, ax = plt.subplots(figsize=(7, 5)); fig.patch.set_facecolor("#fff")
        im = ax.imshow(ndvi_map, cmap="RdYlGn", vmin=-0.2, vmax=1.0, interpolation="bilinear")
        plt.colorbar(im, ax=ax, label="NDVI Value", shrink=0.8)
        ax.set_title("NDVI Satellite Map", fontsize=11, fontweight="bold", color="#1a2e1a")
        ax.set_xlabel("East →", fontsize=8); ax.set_ylabel("North ↑", fontsize=8); ax.tick_params(labelsize=7)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    with s2:
        st.markdown('<div class="card"><div class="card-header">📈 NDVI Time Series</div><div class="card-body">', unsafe_allow_html=True)
        if DATA_LOADED:
            farm_id_map = {row["Farm Name"]: row["Farm ID"] for _, row in df_farms.iterrows()}
            fid = farm_id_map.get(selected_farm, "FA001")
            ndvi_data = df_sensors[df_sensors["Farm ID"] == fid].sort_values("Date")
            dates_sat = ndvi_data["Date"]
            ndvi_ts   = ndvi_data["NDVI"]
            baseline  = float(ndvi_ts.mean())
        else:
            dates_sat = pd.date_range("2024-01-01", periods=52, freq="W")
            ndvi_ts   = 0.3 + 0.4 * np.sin(np.linspace(0, 4 * np.pi, 52)) + np.random.normal(0, 0.05, 52)
            baseline  = 0.3

        fig2, ax2 = plt.subplots(figsize=(7, 5)); fig2.patch.set_facecolor("#fff"); ax2.set_facecolor("#f4f9f4")
        ax2.plot(dates_sat, ndvi_ts, color="#4caf50", linewidth=2)
        ax2.fill_between(dates_sat, ndvi_ts, baseline, where=(ndvi_ts >= baseline), alpha=0.25, color="#4caf50", label="Above baseline")
        ax2.fill_between(dates_sat, ndvi_ts, baseline, where=(ndvi_ts < baseline),  alpha=0.25, color="#f44336", label="Below baseline")
        ax2.axhline(baseline, color="#795548", linestyle="--", linewidth=1, label=f"Baseline ({baseline:.2f})")
        ax2.set_ylabel("NDVI", fontsize=9); ax2.tick_params(labelsize=8)
        ax2.spines[["top","right"]].set_visible(False); ax2.grid(axis="y", alpha=0.3); ax2.legend(fontsize=8, framealpha=0)
        ax2.set_title(f"NDVI Trend — {selected_farm.split('–')[0].strip()}", fontsize=11, fontweight="bold", color="#1a2e1a")
        st.pyplot(fig2, use_container_width=True); plt.close()
        st.markdown('</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><div class="card-header">🌈 Multi-Band Spectral Analysis</div><div class="card-body">', unsafe_allow_html=True)
    bands = ["Blue (490nm)","Green (560nm)","Red (665nm)","Red-Edge (705nm)","NIR (842nm)","SWIR (1610nm)"]
    reflectance = {
        "Healthy Crop":  [0.04, 0.10, 0.05, 0.12, 0.45, 0.22],
        "Stressed Crop": [0.06, 0.09, 0.09, 0.09, 0.30, 0.28],
        "Bare Soil":     [0.08, 0.12, 0.15, 0.16, 0.20, 0.30],
    }
    fig3, ax3 = plt.subplots(figsize=(12, 3.5)); fig3.patch.set_facecolor("#fff"); ax3.set_facecolor("#f4f9f4")
    bclrs = {"Healthy Crop":"#4caf50","Stressed Crop":"#ffc107","Bare Soil":"#795548"}
    x_pos = np.arange(len(bands)); width = 0.25
    for i, (label, vals) in enumerate(reflectance.items()):
        ax3.bar(x_pos + i * width, vals, width=width, label=label, color=bclrs[label], alpha=0.85, edgecolor="white")
    ax3.set_xticks(x_pos + width); ax3.set_xticklabels(bands, fontsize=8, rotation=15)
    ax3.set_ylabel("Reflectance", fontsize=9); ax3.tick_params(labelsize=8)
    ax3.legend(fontsize=9, framealpha=0); ax3.spines[["top","right"]].set_visible(False); ax3.grid(axis="y", alpha=0.3)
    st.pyplot(fig3, use_container_width=True); plt.close()
    st.markdown('</div></div>', unsafe_allow_html=True)


# ─── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:20px 0 6px;color:#5a7a5a;font-size:0.78rem;">
  🌾 <strong>AgriVision</strong> — Smart Agriculture Monitoring System &nbsp;|&nbsp;
  Built with Python · Streamlit · OpenCV · Matplotlib &nbsp;|&nbsp;
  Dataset: agrivision_dataset.xlsx (5 sheets · 650+ records)
</div>
""", unsafe_allow_html=True)