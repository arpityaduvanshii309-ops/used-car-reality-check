import streamlit as st
import time

# 1. Page Configuration & Forced Premium UI Framework
st.set_page_config(page_title="Used-Car Reality Check AI", page_icon="🏎️", layout="wide")

st.markdown("""
    <style>
    [data-testid="stAppViewContainer"], [data-testid="stHeader"], .main {
        background: linear-gradient(135deg, #050716 0%, #0d153a 50%, #06091f 100%) !important;
        background-size: 400% 400% !important;
        animation: cyberAnimation 12s ease infinite !important;
    }
    @keyframes cyberAnimation {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    div[data-testid="stMetric"] {
        background: rgba(15, 23, 42, 0.75) !important;
        border: 1px solid #3b82f6 !important;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.35) !important;
        padding: 20px !important;
        border-radius: 12px !important;
    }
    .specs-box {
        background: rgba(30, 41, 59, 0.8) !important;
        border-left: 6px solid #6366f1 !important;
        border-radius: 8px;
        padding: 22px;
        color: #e2e8f0;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #3b82f6; font-size: 42px; text-shadow: 0 0 20px #3b82f6;'>🏎️ AUTOMATED VEHICLE REALITY INSPECTOR</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 16px;'>Live Forensic Telemetry Analysis & Neural Valuation Architecture</p>", unsafe_allow_html=True)
st.divider()

tab1, tab2 = st.tabs(["📊 Live Core Appraisal & Analytics", "🧠 ML Training Pipeline Core"])

indian_car_db = {
    "Maruti Suzuki": {
        "models": ["Swift", "Baleno", "Brezza", "Ertiga"],
        "body_type": "Hatchback / MPV Crossover Layout",
        "engine_cc": "1197 cc - 1462 cc K-Series DualJet Engine",
        "transmission": "5-Speed Manual Framework / AMT Control",
        "mileage": "20.5 - 22.8 KM/L (Optimum Fuel Utility)",
        "fuel_tank": "37 - 45 Liters Capacity",
        "tyre_type": "15/16-inch Low Resistance Radial Tubeless Steel",
        "safety_rating": "3-Star Global NCAP Integrity Scale",
        "colors": ["Pearl Arctic White", "Nexa Blue Array", "Opulent Red Core"],
        "image_url": "https://unsplash.com",
        "base_price": 650000
    },
    "Hyundai": {
        "models": ["i20", "Venue", "Creta", "Verna"],
        "body_type": "Aero Aerodynamic Sedan / Urban Compact SUV",
        "engine_cc": "1197 cc Kappa Engine / 1493 cc CRDi Diesel Turbo",
        "transmission": "6-Speed Manual Matrix / Smart IVT / 7-Speed DCT",
        "mileage": "17.4 - 21.2 KM/L High Output",
        "fuel_tank": "37 - 50 Liters Engineered Tank",
        "tyre_type": "16/17-inch Premium High-Grip Silica Radial Compound",
        "safety_rating": "3-Star Global NCAP Standard Profile",
        "colors": ["Atlas Polar White", "Abyss Midnight Black", "Fiery Metallic Red"],
        "image_url": "https://unsplash.com",
        "base_price": 800000
    },
    "Tata": {
        "models": ["Tiago", "Altroz", "Nexon", "Harrier"],
        "body_type": "Reinforced High-Strength Hatchback / Heavy Premium SUV",
        "engine_cc": "1199 cc Revotron Petrol / 1956 cc Kryotec Turbo Diesel",
        "transmission": "6-Speed Synchronized Manual / DCA Shift",
        "mileage": "16.8 - 19.2 KM/L Heavy Shell Variant",
        "fuel_tank": "44 - 50 Liters Safety Block",
        "tyre_type": "16/18-inch Wide Aspect Tough Terrain Wall Tubeless",
        "safety_rating": "5-Star Global NCAP Matrix (🏆 Structural Safety Leader)",
        "colors": ["Stardust Ash Grey", "Oberon Midnight Black (Dark Edition)"],
        "image_url": "https://unsplash.com",
        "base_price": 750000
    },
    "Mahindra": {
        "models": ["Thar", "Scorpio-N", "XUV700", "Bolero"],
        "body_type": "Ladder-Frame Rugged SUV / Hardcore 4x4 Mechanical Module",
        "engine_cc": "1997 cc mStallion Petrol Turbo / 2184 cc mHawk Heavy Diesel",
        "transmission": "6-Speed Heavy Duty Manual / Torque Converter Automatic",
        "mileage": "12.4 - 16.2 KM/L High Torque Performance",
        "fuel_tank": "57 - 60 Liters Extended Bounds",
        "tyre_type": "17/18-inch Heavy Duty Thick Wall All-Terrain (A/T) Radial",
        "safety_rating": "5-Star Global NCAP Structural Certification",
        "colors": ["Napoli Carbon Black", "Red Rage Active", "Deep Forest Green"],
        "image_url": "https://unsplash.com",
        "base_price": 1100000
    },
    "Toyota": {
        "models": ["Glanza", "Innova Hycross", "Fortuner"],
        "body_type": "Premium Utility Crossover / Hybrid Luxury MPV / D2-Segment SUV",
        "engine_cc": "1987 cc TNGA Self-Charging Hybrid / 2755 cc D-4D Turbo Diesel",
        "transmission": "Intelligent e-CVT Framework / 6-Speed Sequential Automatic",
        "mileage": "14.2 - 23.2 KM/L (Hycross Hybrid Peak Thermal Efficiency)",
        "fuel_tank": "52 - 80 Liters Utility Cell",
        "tyre_type": "16/18-inch High-Mileage Highway Terrain (H/T) Extended Radial",
        "safety_rating": "5-Star ASEAN NCAP Toughness Evaluation Index",
        "colors": ["Super Crystal White", "Attitude Black Mica", "Avant-Garde Bronze"],
        "image_url": "https://unsplash.com",
        "base_price": 1400000
    },
    "BMW (Luxury Segment)": {
        "models": ["3 Series", "5 Series", "X1", "X5"],
        "body_type": "Monocoque Executive Sedan / Active Sports Activity Vehicle (SAV)",
        "engine_cc": "1998 cc TwinPower Turbo / 2998 cc TwinScroll Inline-6 Engine",
        "transmission": "8-Speed Steptronic Sport Automatic Electronic Selector",
        "mileage": "11.2 - 16.3 KM/L Performance Tuning",
        "fuel_tank": "59 - 83 Liters High Pressure Cell",
        "tyre_type": "18/19-inch Low-Profile High-Performance Run-Flat Tyres (RFT)",
        "safety_rating": "5-Star Euro NCAP Maximum Structural Protocol",
        "colors": ["Alpine Mineral White", "Black Sapphire Metallic", "Phytonic Blue"],
        "image_url": "https://unsplash.com",
        "base_price": 5500000
    }
}

with tab1:
    col_input, col_display = st.columns([1, 1.4], gap="medium")
    with col_input:
        st.markdown("### 🛠️ Telemetry Spec Configurations")
        brand = st.selectbox("Select Car Brand", list(indian_car_db.keys()))
        selected_model = st.selectbox("Select Specific Model", indian_car_db[brand]["models"])
        year = st.slider("Model Year Range", 2010, 2026, 2019)
        km = st.number_input("Odometer Counter (KM)", min_value=0, max_value=500000, value=60000, step=5000)
        fuel_type = st.radio("Fuel Type Array Selector", ["Petrol", "Diesel", "CNG", "Electric/EV"], horizontal=True)
        listed_price = st.number_input("Asking Market Price (₹)", min_value=0, value=550000, step=25000)
        st.divider()
        st.markdown("### 📸 Live Image Verification Frame")
        st.image(indian_car_db[brand]["image_url"], caption=f"Neural Render Node: {brand} Specifications", use_column_width=True)

    car_age = max(1, 2026 - year)
    base_val = indian_car_db[brand]["base_price"]
    if selected_model in ["Creta", "Harrier", "Scorpio-N", "XUV700", "Innova Hycross", "Fortuner", "X5"]:
        base_val *= 1.5  
    estimated_fair_price = base_val * ((0.87) ** car_age) - (km * 1.9)
    if fuel_type == "Diesel": estimated_fair_price *= 1.05
    elif fuel_type == "Electric/EV": estimated_fair_price *= 0.88  
    estimated_fair_price = max(base_val * 0.12, estimated_fair_price)

    trust_score = 100
    red_flags = []
    if listed_price < (estimated_fair_price * 0.70):
        trust_score -= 40
        red_flags.append("🚨 **Critical Price Anomaly:** Price is suspiciously low. High risk of structural damage.")
    if km < 9000 and car_age > 3:
        trust_score -= 30
        red_flags.append("🚨 **Odometer Rollback Warning:** Extremely low mileage for a vehicle of this age.")
    if km >= 85000:
        trust_score -= 15
        red_flags.append("⚠️ **Imminent Wear Lifecycle:** Vehicle crossed major mechanical thresholds.")

    with col_display:
        st.markdown("### 📑 Factory Complete Diagnostics Sheet")
        st.markdown(f"""
        <div class='specs-box'>
            <b>📂 Body Architecture Profile:</b> {indian_car_db[brand]['body_type']}<br>
            <b>⚙️ Engine Capacity Blocks:</b> {indian_car_db[brand]['engine_cc']}<br>
            <b>🕹️ Transmission Selector:</b> {indian_car_db[brand]['transmission']}<br>
            <b>⛽ Dynamic Fuel Mileage Scale:</b> {indian_car_db[brand]['mileage']}<br>
            <b>🛢️ Fuel Tank Capacity Bounds:</b> {indian_car_db[brand]['fuel_tank']}<br>
            <b>🛞 Tyre Structure Layer:</b> {indian_car_db[brand]['tyre_type']}<br>
            <b>🛡️ Safety Evaluation Metric:</b> {indian_car_db[brand]['safety_rating']}<br>
            <b>🎨 Available Factory Shades:</b> {', '.join(indian_car_db[brand]['colors'])}
        </div>
        """, unsafe_allow_html=True)
        st.divider()
        st.markdown("### 📊 Live Forensic Diagnostics Panel")
        if trust_score >= 80:
            st.success(f"🛡️ Car Trust Score: {trust_score}% | VERIFIED SECURE PROFILE")
        elif trust_score >= 50:
            st.warning(f"⚠️ Car Trust Score: {trust_score}% | MODERATE SYSTEM RISK")
        else:
            st.error(f"❌ Car Trust Score: {trust_score}% | FRAUD INTENT DETECTED")
        st.progress(trust_score / 100)
        metric_col1, metric_col2 = st.columns(2)
        with metric_col1:
            st.metric("Estimated Target Fair Value", f"₹{estimated_fair_price:,.0f}")
        with metric_col2:
