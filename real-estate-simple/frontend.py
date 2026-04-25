import streamlit as st
import requests

# Page config
st.set_page_config(page_title="House Price Predictor", page_icon="🏠", layout="centered")

# Custom CSS for UI + animation
st.balloons()
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #74ebd5, #ACB6E5);
}

.main {
    background-color: rgba(255,255,255,0.9);
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
}

h1 {
    text-align: center;
    color: #333;
}

.stButton button {
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #764ba2, #667eea);
}

.result-box {
    background: #f1f3f6;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    font-size: 22px;
    color: #222;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🏠 House Price Predictor</h1>", unsafe_allow_html=True)

# Inputs
col1, col2 = st.columns(2)

with col1:
    area = st.number_input("📏 Area (sq ft)", min_value=0)

with col2:
    bedrooms = st.number_input("🛏 Bedrooms", min_value=0)

# Predict button
if st.button("🚀 Predict Price"):

    with st.spinner("🔄 Calculating best price..."):
        try:
            res = requests.get(
                "http://127.0.0.1:8000/predict",
                params={"area": area, "bedrooms": bedrooms}
            )

            data = res.json()
            price = data["predicted_price"]

            st.markdown(
                f'<div class="result-box">💰 Estimated Price: ₹ {price:,.0f}</div>',
                unsafe_allow_html=True
            )

        except:
            st.error("❌ Failed to connect to backend")