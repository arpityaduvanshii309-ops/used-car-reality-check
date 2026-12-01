import streamlit as st
import pandas as pd
import joblib
import os
import time

st.set_page_config(page_title="CarSure AI Engine", page_icon="🏎️", layout="wide")

# Force-retrain the model on first launch if files do not exist
if not os.path.exists("models/car_price_model.pkl"):
    with st.spinner("Initializing neural training array indices... Please wait."):
        import train_model
        time.sleep(1)

# Custom High-End Styling Overrides
st.markdown("""
<style>
[data-testid="stAppViewContainer"], [data-testid="stHeader"], .main {
    background: radial-gradient(circle at center, #0b0f24 0%, #03040e 100%) !important;
}
div[data-testid="stMetric"] {
    background: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid #4f46e5 !important;
    box-shadow: 0 0 15px rgba(79, 70, 229, 0.35) !important;
    padding: 20px !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #4F46E5;'>🏎️ CARSURE AI - FORENSIC HUB</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8;'>Live Random Forest Inference Regression Engine</p>", unsafe_allow_html=True)
st.divider()

if os.path.exists("models/car_price_model.pkl") and os.path.exists("models/metrics.pkl"):
    pipeline = joblib.load("models/car_price_model.pkl")
    metrics = joblib.load("models/metrics.pkl")

    col_in, col_out = st.columns([1, 1.4], gap="medium")

    with col_in:
        st.markdown("### 🛠️ Parametric Spec Tensors")
        brand = st.selectbox("Brand Name Matrix", ["Maruti", "Hyundai", "Tata", "Mahindra", "Toyota"])
        
        models_map = {
            "Maruti": ["Swift", "Baleno", "Brezza", "Ertiga"],
            "Hyundai": ["i20", "Venue", "Creta", "Verna"],
            "Tata": ["Tiago", "Altroz", "Nexon", "Harrier"],
            "Mahindra": ["Thar", "Scorpio-N", "XUV700", "Bolero"],
            "Toyota": ["Glanza", "Innova Hycross", "Fortuner"]
        }
        
        selected_model = st.selectbox("Variant Target", models_map[brand])
        year = st.slider("Manufacturing Year Delta", 2012, 2026, 2020)
        km = st.number_input("Odometer Tracker (Total KM)", min_value=0, max_value=300000, value=50000)
        fuel = st.radio("Fuel Cell Layout", ["Petrol", "Diesel", "CNG", "Electric"], horizontal=True)
        transmission = st.radio("Gear Transmission Framework", ["Manual", "Automatic"], horizontal=True)
        owner = st.selectbox("Ownership Node Scale", ["First", "Second", "Third"])
        city = st.selectbox("Target Regional Metro Location", ["Delhi", "Mumbai", "Lucknow", "Chandigarh", "Bangalore"])
        listed_price = st.number_input("Seller Asking Counter (₹)", min_value=0, value=600000)

    input_data = pd.DataFrame([{
        "brand": brand, "model": selected_model, "year": year, "km_driven": km,
        "fuel": fuel, "transmission": transmission, "owner": owner, "city": city
    }])

    # FIXED: Extracting single data value float array scalar securely using [0]
    raw_pred = pipeline.predict(input_data)
    predicted_price = float(raw_pred[0])
    predicted_price = max(50000, predicted_price)

    with col_out:
        st.markdown("### 📊 Live Analytics Matrix")
        m_col1, m_col2 = st.columns(2)
        m_col1.metric("Predicted Core AI Value", f"₹{predicted_price:,.0f}")
        
        age = 2026 - year
        projected_maintenance = 10000 + (age * 3000) + (km * 0.12)
        m_col2.metric("Neural Maintenance Overhead", f"₹{projected_maintenance:,.0f}/yr")
        
        st.divider()
        st.markdown("### 🚨 Forensic Scam Discrepancy Matrix")
        if listed_price < (predicted_price * 0.72):
            st.error("🚨 **Critical Value Drop Variant:** Price layout is lower than statistical target boundaries. Potential structural frame alignment damage.")
        if km < 8000 and age > 3:
            st.warning("🚨 **Odometer Counter Discrepancy:** Implausible total mileage relative to age matrix thresholds. High rollback probability.")
        if km >= 90000:
            st.info("⚠️ **High Strain Wear Phase:** Cross-benchmarks met. High financial overhead expected for manual chassis components update.")
            
        st.divider()
        st.markdown("### 🧠 Backend Validation Metrics Matrix")
        st.write(f"📂 **Model Family:** Random Forest Regressor")
        st.write(f"📈 **R² Pipeline System Accuracy Score:** `{metrics['R2']:.4f}`")
        st.write(f"📉 **Mean Absolute Error Vector (MAE):** `₹{metrics['MAE']:,.2f}`")
        st.write(f"🔢 **Data Array Slices Trained:** `{metrics['training_records']:,} rows`")
else:
    st.info("🔄 Setup arrays initializing on cloud node. Please refresh this page link in 10 seconds.")
