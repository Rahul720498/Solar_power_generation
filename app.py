import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_model.pkl")

st.set_page_config(
    page_title="Solar Power Generation Prediction",
    page_icon="☀️",
    layout="centered"
)

# --------------------------------------------------------------------------
# Custom CSS + animations
# --------------------------------------------------------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* Animated gradient background */
.stApp {
    background: linear-gradient(-45deg, #FFE29F, #FFA99F, #FF719A, #FDCB82);
    background-size: 400% 400%;
    animation: gradientShift 15s ease infinite;
}

@keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Floating sun icon */
.sun-icon {
    font-size: 70px;
    text-align: center;
    animation: floatSun 3s ease-in-out infinite;
}

@keyframes floatSun {
    0%   { transform: translateY(0px) rotate(0deg); }
    50%  { transform: translateY(-12px) rotate(15deg); }
    100% { transform: translateY(0px) rotate(0deg); }
}

/* Title styling with fade-in-down */
.app-title {
    text-align: center;
    font-size: 2.6rem;
    font-weight: 700;
    color: #4a2c00;
    text-shadow: 2px 2px 6px rgba(255,255,255,0.5);
    animation: fadeInDown 1s ease;
    margin-bottom: 0px;
}

.app-subtitle {
    text-align: center;
    font-size: 1.05rem;
    color: #5a3d00;
    animation: fadeIn 1.6s ease;
    margin-bottom: 25px;
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-25px); }
    to   { opacity: 1; transform: translateY(0); }
}

@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}

/* Glassmorphism card wrapping the form */
.glass-card {
    background: rgba(255, 255, 255, 0.35);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 30px 30px 10px 30px;
    border: 1px solid rgba(255, 255, 255, 0.5);
    box-shadow: 0 8px 32px rgba(31, 38, 135, 0.15);
    animation: slideUp 0.8s ease;
    margin-bottom: 25px;
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(30px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* Number inputs */
div[data-testid="stNumberInput"] input {
    border-radius: 10px !important;
    border: 1px solid #ffb14e !important;
    transition: all 0.3s ease;
}

div[data-testid="stNumberInput"] input:focus {
    box-shadow: 0 0 0 3px rgba(255, 152, 0, 0.35) !important;
    transform: scale(1.02);
}

label {
    font-weight: 600 !important;
    color: #4a2c00 !important;
}

/* Predict button */
div.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #ff9a44, #ff5f6d);
    color: white;
    font-weight: 700;
    font-size: 1.1rem;
    padding: 0.7em 0;
    border: none;
    border-radius: 14px;
    box-shadow: 0 4px 15px rgba(255, 95, 109, 0.4);
    transition: all 0.25s ease;
    animation: pulse 2.5s infinite;
}

div.stButton > button:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 8px 22px rgba(255, 95, 109, 0.55);
    filter: brightness(1.05);
}

div.stButton > button:active {
    transform: translateY(0px) scale(0.98);
}

@keyframes pulse {
    0%   { box-shadow: 0 0 0 0 rgba(255, 95, 109, 0.45); }
    70%  { box-shadow: 0 0 0 14px rgba(255, 95, 109, 0); }
    100% { box-shadow: 0 0 0 0 rgba(255, 95, 109, 0); }
}

/* Success result box */
div[data-testid="stAlert"] {
    border-radius: 14px;
    animation: popIn 0.5s ease;
    font-size: 1.15rem;
    font-weight: 600;
}

@keyframes popIn {
    0%   { opacity: 0; transform: scale(0.85); }
    100% { opacity: 1; transform: scale(1); }
}

/* Footer */
.footer {
    text-align: center;
    color: #6b4a00;
    font-size: 0.85rem;
    margin-top: 30px;
    opacity: 0.8;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------
st.markdown('<div class="sun-icon">☀️</div>', unsafe_allow_html=True)
st.markdown('<div class="app-title">Solar Power Generation Prediction</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">Enter the weather conditions below to predict expected solar power output</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------------------------------
# Input form (wrapped in a glass card)
# --------------------------------------------------------------------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    distance_to_solar_noon = st.number_input("📍 Distance to Solar Noon", value=0.0)
    wind_direction = st.number_input("🧭 Wind Direction", value=0.0)
    sky_cover = st.number_input("☁️ Sky Cover", value=0.0)
    humidity = st.number_input("💧 Humidity", value=0.0)
    average_pressure = st.number_input("🌡️ Average Pressure (Period)", value=0.0)

with col2:
    temperature = st.number_input("🌤️ Temperature", value=20.0)
    wind_speed = st.number_input("💨 Wind Speed", value=0.0)
    visibility = st.number_input("👁️ Visibility", value=0.0)
    average_wind_speed = st.number_input("🍃 Average Wind Speed (Period)", value=0.0)

predict_clicked = st.button("🔆 Predict Solar Power")

st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------
# Prediction
# --------------------------------------------------------------------------
if predict_clicked:

    # IMPORTANT: column names and order must exactly match the training
    # data the model was fit on (see models.ipynb -> X = df.drop("power-generated")).
    # The raw CSV uses hyphens (and parentheses for two columns), NOT underscores.
    input_data = pd.DataFrame({
        "distance-to-solar-noon": [distance_to_solar_noon],
        "temperature": [temperature],
        "wind-direction": [wind_direction],
        "wind-speed": [wind_speed],
        "sky-cover": [sky_cover],
        "visibility": [visibility],
        "humidity": [humidity],
        "average-wind-speed-(period)": [average_wind_speed],
        "average-pressure-(period)": [average_pressure]
    })

    with st.spinner("Calculating prediction..."):
        prediction = model.predict(input_data)

    st.success(f"⚡ Predicted Solar Power Generation: **{prediction[0]:.2f}**")
    st.balloons()

st.markdown('<div class="footer">Built with Streamlit • XGBoost Regressor</div>', unsafe_allow_html=True)