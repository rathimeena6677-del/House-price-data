import streamlit as st
import pickle
import numpy as np

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ----------------------------
# Custom CSS for a creative look
# ----------------------------
st.markdown("""
<style>
    /* Overall background */
    .stApp {
        background: linear-gradient(135deg, #1f1c2c 0%, #928dab 100%);
    }

    /* Hero title */
    .hero-title {
        text-align: center;
        font-size: 2.8rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.2rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.3);
    }
    .hero-subtitle {
        text-align: center;
        font-size: 1.1rem;
        color: #e0e0e0;
        margin-bottom: 2rem;
    }

    /* Card container */
    .input-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        margin-bottom: 1.5rem;
    }

    /* Result card */
    .result-card {
        background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        margin-top: 1.5rem;
        animation: fadeIn 0.6s ease-in;
    }
    .result-price {
        font-size: 2.4rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
    }
    .result-label {
        font-size: 1rem;
        color: #f0fff0;
        margin-bottom: 0.5rem;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Predict button */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #ff512f 0%, #dd2476 100%);
        color: white;
        font-weight: 700;
        font-size: 1.1rem;
        padding: 0.7rem 0;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(221, 36, 118, 0.4);
        transition: transform 0.2s ease;
    }
    div.stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(221, 36, 118, 0.6);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #cfcfcf;
        font-size: 0.85rem;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Hero Section
# ----------------------------
st.markdown('<div class="hero-title">🏠 House Price Predictor</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Get an instant, data-driven estimate of your dream home\'s value</div>',
    unsafe_allow_html=True
)

# ----------------------------
# Load Model
# ----------------------------
@st.cache_resource
def load_model():
    with open("model_pickle", "rb") as f:
        return pickle.load(f)

model = load_model()

# ----------------------------
# Input Card
# ----------------------------
st.markdown('<div class="input-card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    area = st.number_input("📐 Area (Sq. Ft)", min_value=100, max_value=20000, value=1200, step=50)
    bedrooms = st.number_input("🛏️ Bedrooms", min_value=1, max_value=10, value=2, step=1)
with col2:
    bathrooms = st.number_input("🛁 Bathrooms", min_value=1, max_value=10, value=2, step=1)

predict_btn = st.button("🔮 Predict Price")

st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------
# Prediction
# ----------------------------
if predict_btn:
    try:
        input_data = np.array([[area, bedrooms, bathrooms]])
        prediction = model.predict(input_data)[0]

        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Estimated House Price</div>
            <p class="result-price">₹ {prediction:,.2f}</p>
        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        st.error(f"Something went wrong while predicting: {e}")

# ----------------------------
# Footer
# ----------------------------
st.markdown(
    '<div class="footer">Built with ❤️ using Streamlit &nbsp;|&nbsp; Model: Polynomial Regression</div>',
    unsafe_allow_html=True
)
