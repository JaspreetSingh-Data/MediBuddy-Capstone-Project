
import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MediBuddy | Insurance Predictor",
    page_icon="🏥",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
saved_data = joblib.load("gradient_boosting_model.pkl")

model = saved_data["model"]
model_columns = saved_data["columns"]

# ---------------- CUSTOM THEME ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f2f7fb, #e9f5f5);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.brand {
    background: #102B46;
    padding: 24px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.logo {
    background: #16B8A6;
    color: white;
    padding: 12px;
    border-radius: 12px;
    font-size: 27px;
    display: inline-block;
}

.brand h1 {
    color: white;
    margin: 8px 0 3px 0;
}

.brand p {
    color: #B8D9E2;
    margin: 0;
}

.section-card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #e0e9ef;
    margin-bottom: 20px;
}

div.stButton > button {
    background: linear-gradient(90deg, #087F8C, #16B8A6);
    color: white;
    border: none;
    border-radius: 10px;
    height: 50px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: #087F8C;
    color: white;
    border: none;
}

.result-card {
    background: #E0F7F1;
    border-left: 6px solid #16B8A6;
    padding: 25px;
    border-radius: 14px;
    margin-top: 20px;
}

.result-label {
    color: #087F70;
    font-size: 15px;
    font-weight: bold;
}

.result-price {
    color: #087F70;
    font-size: 35px;
    font-weight: 800;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🏥 MediBuddy")
    st.caption("Insurance Prediction Portal")
    st.divider()

    st.markdown("### Navigation")
    st.info("📊 Insurance Predictor")

    st.divider()
    st.markdown("### About Project")
    st.write(
        "This application uses a trained "
        "Gradient Boosting model to estimate "
        "medical insurance charges."
    )

    st.divider()
    st.caption("Machine Learning Capstone Project")
    st.caption("Model: Gradient Boosting Regressor")

# ---------------- HEADER ----------------
st.markdown("""
<div class="brand">
    <div class="logo">✚</div>
    <h1>MediBuddy Insurance Predictor</h1>
    <p>Your Health. Your Protection. Smarter Predictions.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INTRODUCTION ----------------
st.markdown("## 👋 Welcome!")
st.write(
    "Enter customer details below to estimate "
    "medical insurance charges using machine learning."
)

# ---------------- INPUT FORM ----------------
st.markdown('</div>', unsafe_allow_html=True)
st.markdown("### 👤 Customer Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "🎂 Age",
        min_value=18,
        max_value=100,
        value=30
    )

    sex = st.selectbox(
        "⚧ Gender",
        ["male", "female"]
    )

    bmi = st.number_input(
        "⚖️ Body Mass Index (BMI)",
        min_value=10.0,
        max_value=60.0,
        value=25.0,
        step=0.1
    )

with col2:
    children = st.number_input(
        "👨‍👩‍👧 Number of Children",
        min_value=0,
        max_value=10,
        value=0
    )

    smoker = st.selectbox(
        "🚬 Smoking Status",
        ["no", "yes"]
    )

    region = st.selectbox(
        "📍 Region",
        ["northeast", "northwest", "southeast", "southwest"]
    )

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PREDICTION ----------------
if st.button("✨ Predict Insurance Charges"):

    input_data = pd.DataFrame([{
        "age": age,
        "bmi": bmi,
        "children": children,
        "sex": sex,
        "smoker": smoker,
        "region": region
    }])

    input_encoded = pd.get_dummies(
        input_data,
        columns=["sex", "smoker", "region"],
        drop_first=True,
        dtype=int
    )

    input_encoded = input_encoded.reindex(
        columns=model_columns,
        fill_value=0
    )

    prediction = model.predict(input_encoded)[0]

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">
            YOUR ESTIMATED INSURANCE CHARGES
        </div>
        <div class="result-price">
            ₹{prediction:,.2f}
        </div>
        <p style="color:#287D70;">
            Prediction generated using Gradient Boosting.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Note: This is a machine learning estimate, "
        "not an official insurance quotation."
    )

# ---------------- FOOTER ----------------
st.divider()

st.markdown(
    "<center style='color:#64748b;'>"
    "🏥 MediBuddy Insurance Predictor | "
    "Machine Learning Capstone Project"
    "</center>",
    unsafe_allow_html=True
)

