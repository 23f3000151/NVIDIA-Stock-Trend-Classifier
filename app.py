# =========================
# PATH FIX (IMPORTANT)
# =========================
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# =========================
# IMPORTS
# =========================
import streamlit as st
import pandas as pd
import xgboost as xgb
from datetime import datetime

from AI.explainer import explain_prediction
from AI.gpt_chatbot import gpt_chat

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="NVIDIA Stock AI Predictor",
    page_icon="📈",
    layout="centered"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown(
    """
    <style>
    .main {
        background-color: #f8f9fc;
    }

    .card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 16px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.06);
        margin-bottom: 1.5rem;
    }

    .section-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
    }

    .pred-up {
        background: linear-gradient(90deg, #d4f8e8, #e8fff6);
        padding: 1rem;
        border-radius: 12px;
        font-weight: 600;
    }

    .pred-down {
        background: linear-gradient(90deg, #ffe0e0, #fff0f0);
        padding: 1rem;
        border-radius: 12px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# LOAD MODEL
# =========================
model = xgb.Booster()
model.load_model("xgb_nvidia_model.json")

feature_columns = [
    "Open", "High", "Low", "Close", "Volume",
    "Return%", "Volatility", "Year", "Month", "DayOfWeek"
]

# =========================
# HEADER WITH IMAGE
# =========================
# =========================
# HEADER
# =========================
st.markdown('<div class="card">', unsafe_allow_html=True)

col1, col2 = st.columns([1, 4])

with col1:
    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/2/21/Nvidia_logo.svg",
        width=90
    )

with col2:
    st.markdown(
        """
        <h1>📈 NVIDIA Stock Movement Predictor</h1>
        <p style="color:#6c757d;">
        AI-powered stock trend prediction with explanation and GPT-based assistant
        </p>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# INPUT SECTION
# =========================
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">📊 Market Inputs</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    open_price = st.number_input("Open Price", value=00.0)
    high = st.number_input("High Price", value=00.0)
    volume = st.number_input("Volume", value=1_000_000)

with col2:
    low = st.number_input("Low Price", value=00.0)
    close = st.number_input("Close Price", value=00.0)

predict_clicked = st.button("🚀 Predict Stock Movement")
st.markdown('</div>', unsafe_allow_html=True)

# =========================
# PREDICTION LOGIC
# =========================
if predict_clicked:
    return_pct = ((close - open_price) / open_price) * 100
    volatility = ((high - low) / open_price) * 100

    today = datetime.today()
    year = today.year
    month = today.month
    dayofweek = today.weekday()

    input_df = pd.DataFrame(
        [[open_price, high, low, close, volume,
          return_pct, volatility, year, month, dayofweek]],
        columns=feature_columns
    )

    dinput = xgb.DMatrix(input_df)
    prob = model.predict(dinput)[0]
    prediction = int(prob >= 0.5)

    # Store values in session state
    st.session_state["prob"] = prob
    st.session_state["volatility"] = volatility
    st.session_state["prediction"] = prediction

    # =========================
    # RESULT CARD
    # =========================
    if prediction == 1:
        st.markdown(
            f"""
            <div class="card pred-up">
                📈 <b>UP Trend Detected</b><br>
                Confidence: {prob:.2%}
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div class="card pred-down">
                📉 <b>DOWN / STABLE Trend</b><br>
                Confidence: {prob:.2%}
            </div>
            """,
            unsafe_allow_html=True
        )

    # =========================
    # AI EXPLANATION
    # =========================
    features_dict = {
        "Return%": return_pct,
        "Volatility": volatility,
        "Volume": volume
    }

    ai_explanation = explain_prediction(features_dict, prob)

    st.markdown(
        """
        <div class="card">
            <div class="section-title">🧠 AI Explanation</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(ai_explanation)

# =========================
# GPT CHATBOT
# =========================
st.markdown(
    """
    <div class="card">
        <div class="section-title">🤖 Ask AI (GPT-powered)</div>
    </div>
    """,
    unsafe_allow_html=True
)

if "prob" in st.session_state:
    user_question = st.text_input(
        "Ask about stock movement, confidence, volatility, or reasoning",
        placeholder="e.g. Why is confidence high today?"
    )

    if user_question:
        context = {
            "prob": st.session_state["prob"],
            "volatility": st.session_state["volatility"],
            "prediction": "UP" if st.session_state["prediction"] == 1 else "DOWN / SAME"
        }

        with st.spinner("AI is thinking..."):
            ai_reply = gpt_chat(user_question, context)

        st.success(ai_reply)
else:
    st.info("👉 Please run a prediction first to enable AI chat.")

# =========================
# ADVANCED OPTIONS
# =========================
with st.expander("⚙️ Advanced AI Options"):
    st.checkbox("Use RSI")
    st.checkbox("Include News Sentiment")
    st.checkbox("Use LSTM Model")
