import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from urllib.parse import quote

# ---------- Page config ----------
st.set_page_config(page_title="CardioScan AI", page_icon="🫀", layout="wide")

# ---------- Backgrounds ----------
ecg_svg = (
    "<svg xmlns='http://www.w3.org/2000/svg' width='500' height='140' viewBox='0 0 500 140'>"
    "<path d='M0 70 H150 L165 70 L180 25 L198 118 L214 70 H300 L318 55 L336 70 H500' "
    "fill='none' stroke='rgba(80,255,220,0.28)' stroke-width='2.5' stroke-linejoin='round'/>"
    "</svg>"
)
ecg_url = f'url("data:image/svg+xml,{quote(ecg_svg)}")'

BACKGROUNDS = {
    "🌊 Ocean ECG": f"{ecg_url} repeat-x left 92% / 500px 140px, "
                    "linear-gradient(160deg, #021b2b 0%, #053b50 55%, #0a6b6b 100%)",
    "🌌 Midnight Purple": "linear-gradient(135deg, #0f0c29 0%, #302b63 55%, #24243e 100%)",
    "🔥 Crimson Night": "linear-gradient(135deg, #14060f 0%, #3d0a14 55%, #1a0000 100%)",
    "🌿 Aurora": "radial-gradient(circle at 15% 20%, rgba(0,255,170,0.22), transparent 45%), "
                 "radial-gradient(circle at 85% 80%, rgba(120,60,255,0.28), transparent 45%), "
                 "linear-gradient(160deg, #06101f, #0b1d33)",
}

# ---------- Custom CSS ----------
st.markdown("""
<style>
header[data-testid="stHeader"] { background: transparent; }

/* ===== Make ALL text visible ===== */
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
.stApp p, .stApp li, .stApp label, .stApp span,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stRadio"] label,
section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* ===== Sidebar ===== */
section[data-testid="stSidebar"] {
    background: rgba(5, 10, 25, 0.92);
    border-right: 1px solid rgba(255,255,255,0.20);
}

/* ===== Sidebar open/close arrow ===== */
button[data-testid="stSidebarCollapseButton"],
div[data-testid="stSidebarCollapsedControl"] button,
button[data-testid="stExpandSidebarButton"],
div[data-testid="collapsedControl"] button {
    background: rgba(255,255,255,0.15) !important;
    border: 1px solid rgba(255,255,255,0.5) !important;
    border-radius: 10px !important;
    opacity: 1 !important;
}
button[data-testid="stSidebarCollapseButton"] *,
div[data-testid="stSidebarCollapsedControl"] *,
button[data-testid="stExpandSidebarButton"] *,
div[data-testid="collapsedControl"] *,
[data-testid="stIconMaterial"] {
    color: #ffffff !important;
    fill: #ffffff !important;
    opacity: 1 !important;
}

/* ===== Text inputs ===== */
.stApp input, .stApp textarea {
    color: #ffffff !important;
    background-color: rgba(15, 25, 55, 0.95) !important;
    -webkit-text-fill-color: #ffffff !important;
}
.stApp div[data-baseweb="input"],
.stApp div[data-baseweb="base-input"] {
    background-color: rgba(15, 25, 55, 0.95) !important;
    border: 1px solid rgba(255,255,255,0.45) !important;
    border-radius: 10px !important;
}

/* ===== Number input +/- buttons ===== */
.stApp button[data-testid="stNumberInputStepDown"],
.stApp button[data-testid="stNumberInputStepUp"] {
    background-color: #2a3d78 !important;
    color: #ffffff !important;
}
.stApp button[data-testid="stNumberInputStepDown"] svg,
.stApp button[data-testid="stNumberInputStepUp"] svg {
    fill: #ffffff !important;
    color: #ffffff !important;
}

/* ===== DROPDOWNS (selectbox) with visible arrow ===== */
.stApp div[data-baseweb="select"] > div {
    background-color: #0f1937 !important;
    border: 1px solid rgba(255,255,255,0.45) !important;
    border-radius: 10px !important;
    overflow: hidden;
}
.stApp div[data-baseweb="select"] div {
    background-color: transparent !important;
    color: #ffffff !important;
}
.stApp div[data-baseweb="select"] > div > div:last-child {
    background-color: #2a3d78 !important;
    min-width: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
}
.stApp div[data-baseweb="select"] svg,
.stApp div[data-baseweb="select"] svg * {
    fill: #ffffff !important;
    color: #ffffff !important;
    stroke: #ffffff !important;
    opacity: 1 !important;
}
.stApp div[data-baseweb="select"] svg {
    width: 22px !important;
    height: 22px !important;
}

/* Dropdown popup list */
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] div[role="listbox"],
div[data-baseweb="popover"] li * {
    background-color: #14224a !important;
    color: #ffffff !important;
}
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: #2f4486 !important;
}

/* ===== Sliders ===== */
.stApp [data-testid="stSliderThumbValue"],
.stApp [data-testid="stSliderTickBarMin"],
.stApp [data-testid="stSliderTickBarMax"],
.stApp [data-testid="stSlider"] * {
    color: #ffffff !important;
}
.stApp [data-testid="stSliderThumbValue"] { font-weight: 700; }

/* ===== Radio buttons ===== */
.stApp [data-baseweb="radio"] > div:first-child {
    border: 2px solid #ffffff !important;
    background-color: rgba(15, 25, 55, 0.95) !important;
}
.stApp [data-baseweb="radio"] label,
.stApp [data-baseweb="radio"] div { color: #ffffff !important; }

/* ===== Tabs ===== */
.stApp button[data-baseweb="tab"] p { color: #d6dbff !important; font-weight: 600; }
.stApp button[data-baseweb="tab"][aria-selected="true"] p { color: #ff6b8a !important; }

/* ===== Hero ===== */
.stApp .hero {
    padding: 2rem 2.2rem;
    border-radius: 22px;
    background: linear-gradient(120deg, #ff4b6e 0%, #8e2de2 60%, #4a00e0 100%);
    box-shadow: 0 10px 40px rgba(142, 45, 226, 0.35);
    margin-bottom: 1.5rem;
}
.stApp .hero h1 { margin: 0; font-size: 2.6rem; color: #ffffff !important; }
.stApp .hero p  { margin: .4rem 0 0; color: #f3e8ff !important; font-size: 1.05rem; }

/* ===== Cards ===== */
.stApp .card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 18px;
    padding: 1.2rem 1.4rem;
}

/* ===== Result boxes ===== */
.stApp .result-high {
    padding: 1.2rem; border-radius: 16px; text-align: center;
    background: linear-gradient(135deg, #ff416c, #ff4b2b);
    font-size: 1.5rem; font-weight: 700; color: #ffffff !important;
    box-shadow: 0 0 30px rgba(255, 65, 108, 0.5);
    animation: pulse 1.6s infinite;
}
.stApp .result-low {
    padding: 1.2rem; border-radius: 16px; text-align: center;
    background: linear-gradient(135deg, #11998e, #38ef7d);
    font-size: 1.5rem; font-weight: 700; color: #04210f !important;
    box-shadow: 0 0 30px rgba(56, 239, 125, 0.4);
}
@keyframes pulse {
    0%   { box-shadow: 0 0 0 0 rgba(255,65,108,.6); }
    70%  { box-shadow: 0 0 0 22px rgba(255,65,108,0); }
    100% { box-shadow: 0 0 0 0 rgba(255,65,108,0); }
}

/* ===== Notes ===== */
.stApp .note-warn {
    padding: .9rem 1.1rem; border-radius: 12px; margin-top: .8rem;
    background: rgba(255, 193, 7, 0.18); border: 1px solid #ffc107;
    color: #fff3cd !important;
}
.stApp .note-ok {
    padding: .9rem 1.1rem; border-radius: 12px; margin-top: .8rem;
    background: rgba(56, 239, 125, 0.15); border: 1px solid #38ef7d;
    color: #d6ffe6 !important;
}

/* ===== Button ===== */
.stApp div.stButton > button {
    width: 100%; border: none; border-radius: 14px; padding: .8rem;
    font-size: 1.1rem; font-weight: 700;
    background: linear-gradient(90deg, #ff4b6e, #8e2de2);
    transition: transform .15s ease, box-shadow .15s ease;
}
.stApp div.stButton > button p { color: #ffffff !important; }
.stApp div.stButton > button:hover {
    transform: translateY(-2px) scale(1.01);
    box-shadow: 0 8px 25px rgba(255, 75, 110, 0.5);
}
</style>
""", unsafe_allow_html=True)

# ---------- Load model ----------
@st.cache_resource
def load_assets():
    return (
        joblib.load("knn_heart_model.pkl"),
        joblib.load("heart_scaler.pkl"),
        joblib.load("heart_columns.pkl"),
    )

model, scaler, expected_columns = load_assets()

# ---------- Sidebar inputs ----------
with st.sidebar:
    bg_choice = st.selectbox("🎨 Background", list(BACKGROUNDS.keys()))
    st.markdown("---")
    st.header("🩺 Patient Details")
    age = st.slider("Age", 18, 100, 40)
    sex = st.radio("Sex", ["M", "F"], horizontal=True)
    chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
    resting_bp = st.number_input("Resting BP (mm Hg)", 80, 200, 120)
    cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
    fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
    resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
    max_hr = st.slider("Max Heart Rate", 60, 220, 150)
    exercise_angina = st.radio("Exercise-Induced Angina", ["Y", "N"], horizontal=True)
    oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
    st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])
    predict = st.button("🔍 Analyze My Heart")

# Apply chosen background
st.markdown(
    f"<style>.stApp {{ background: {BACKGROUNDS[bg_choice]} !important; "
    f"background-attachment: fixed !important; }}</style>",
    unsafe_allow_html=True,
)

# ---------- Hero header ----------
AUTHOR = "Yogesh"
st.markdown(f"""
<div class="hero">
    <h1>🫀 CardioScan AI</h1>
    <p>Heart disease risk prediction powered by a K-Nearest Neighbors model · built by {AUTHOR}</p>
</div>
""", unsafe_allow_html=True)

# ---------- Helper charts ----------
def gauge(prob):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prob * 100,
        number={"suffix": "%", "font": {"size": 46, "color": "white"}},
        title={"text": "Risk Probability", "font": {"color": "#ffffff", "size": 18}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#ffffff",
                     "tickfont": {"color": "#ffffff"}},
            "bar": {"color": "#ffffff", "thickness": 0.25},
            "bgcolor": "rgba(0,0,0,0)",
            "steps": [
                {"range": [0, 35], "color": "#2ecc71"},
                {"range": [35, 65], "color": "#f1c40f"},
                {"range": [65, 100], "color": "#e74c3c"},
            ],
        },
    ))
    fig.update_layout(height=300, paper_bgcolor="rgba(0,0,0,0)",
                      font=dict(color="#ffffff"),
                      margin=dict(t=60, b=10, l=30, r=30))
    return fig

def radar(age, bp, chol, hr, oldpeak):
    cats = ["Age", "Resting BP", "Cholesterol", "Max HR", "Oldpeak"]
    you = [age / 100, bp / 200, chol / 600, hr / 220, oldpeak / 6]
    healthy = [age / 100, 120 / 200, 200 / 600, (220 - age) * 0.85 / 220, 0]
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=healthy + healthy[:1], theta=cats + cats[:1],
        fill="toself", name="Healthy reference",
        line=dict(color="#38ef7d"), fillcolor="rgba(56,239,125,0.15)"))
    fig.add_trace(go.Scatterpolar(r=you + you[:1], theta=cats + cats[:1],
        fill="toself", name="You",
        line=dict(color="#ff4b6e"), fillcolor="rgba(255,75,110,0.25)"))
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 1], gridcolor="#5a6090",
                            tickfont=dict(color="#ffffff")),
            angularaxis=dict(gridcolor="#5a6090", tickfont=dict(color="#ffffff", size=13)),
        ),
        paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#ffffff"),
        height=380, margin=dict(t=30, b=30),
        legend=dict(orientation="h", y=-0.1, font=dict(color="#ffffff")))
    return fig

def factors_chart(flags):
    names = list(flags.keys())
    vals = [1 if v else 0 for v in flags.values()]
    colors = ["#ff4b6e" if v else "#38ef7d" for v in vals]
    fig = go.Figure(go.Bar(
        x=[1] * len(vals), y=names, orientation="h", marker_color=colors,
        text=["⚠ Elevated" if v else "✓ OK" for v in vals],
        textposition="inside", insidetextanchor="middle",
        textfont=dict(color="#0d1021", size=14)))
    fig.update_layout(height=340, paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#ffffff"),
                      xaxis=dict(visible=False, range=[0, 1]),
                      yaxis=dict(tickfont=dict(color="#ffffff", size=13), autorange="reversed"),
                      margin=dict(t=10, b=10))
    return fig

# ---------- Prediction ----------
if predict:
    raw_input = {
        'Age': age, 'RestingBP': resting_bp, 'Cholesterol': cholesterol,
        'FastingBS': fasting_bs, 'MaxHR': max_hr, 'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1,
    }
    input_df = pd.DataFrame([raw_input])
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0
    input_df = input_df[expected_columns]
    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]
    prob = model.predict_proba(scaled_input)[0][1]

    flags = {
        "High BP (>130)": resting_bp > 130,
        "High Cholesterol (>240)": cholesterol > 240,
        "High Fasting Sugar": fasting_bs == 1,
        "Low Max HR": max_hr < (220 - age) * 0.7,
        "ST Depression (>2)": oldpeak > 2,
        "Exercise Angina": exercise_angina == "Y",
        "Flat/Down ST Slope": st_slope in ("Flat", "Down"),
    }

    c1, c2 = st.columns([1, 1])
    with c1:
        st.markdown("### 🧾 Result")
        if prediction == 1:
            st.markdown('<div class="result-high">⚠️ High Risk of Heart Disease</div>',
                        unsafe_allow_html=True)
            st.markdown('<div class="note-warn">Please consult a cardiologist for a proper evaluation.</div>',
                        unsafe_allow_html=True)
        else:
            st.markdown('<div class="result-low">✅ Low Risk of Heart Disease</div>',
                        unsafe_allow_html=True)
            st.markdown('<div class="note-ok">Keep it up: stay active, eat well, and get regular checkups.</div>',
                        unsafe_allow_html=True)
        st.write("")
        m1, m2, m3 = st.columns(3)
        m1.metric("Age", age)
        m2.metric("BP", resting_bp)
        m3.metric("Chol", cholesterol)
    with c2:
        st.plotly_chart(gauge(prob), use_container_width=True)

    tab1, tab2 = st.tabs(["🕸️ You vs Healthy", "📊 Risk Factors"])
    with tab1:
        st.plotly_chart(radar(age, resting_bp, cholesterol, max_hr, oldpeak),
                        use_container_width=True)
    with tab2:
        st.plotly_chart(factors_chart(flags), use_container_width=True)
        st.caption(f"{sum(flags.values())} of {len(flags)} indicators are elevated.")
else:
    st.markdown("""
    <div class="card">
        <h3>👈 Enter your details in the sidebar</h3>
        <p>Fill in your health information and hit <b>Analyze My Heart</b> to get your
        risk score, gauge, radar comparison, and risk-factor breakdown.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.caption("⚕️ Educational project only. Not a medical diagnosis. Always consult a doctor.")