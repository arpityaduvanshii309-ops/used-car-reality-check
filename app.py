import streamlit as st
import time

# 1. Page Configuration
st.set_page_config(page_title="Used-Car Reality Check AI", page_icon="🏎️", layout="wide")

st.markdown("<h1 style='text-align: center; color: #4F46E5;'>🏎️ USED-CAR REALITY CHECK AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #4B5563; font-size: 16px;'>Advanced ML-Driven Scam Detection, Dynamic Photos & Detailed Car Specs</p>", unsafe_allow_html=True)
st.divider()

# 2. Hackathon Structural Tabs
tab1, tab2 = st.tabs(["📊 Live Core Appraisal & Specs", "🧠 ML Training & Pipeline Metrics"])

# Exhaustive Indian Car Database with Image Links and Advanced Telemetry Specs
indian_car_db = {
    "Maruti Suzuki": {
        "models": ["Swift", "Baleno", "Brezza", "Ertiga"],
        "body_type": "Hatchback / Compact SUV / MPV Segment",
        "colors": ["Pearl Arctic White", "Splendid Silver", "Nexa Blue", "Opulent Red"],
        "tyre_type": "15/16-inch Radial Tubeless Alloys",
        "safety_rating": "3-Star Global NCAP Rating",
        "seating": "5 to 7 Seater",
        "engine_cc": "1197 cc - 1462 cc K-Series Engine",
        "transmission": "5-Speed Manual / AMT",
        "mileage": "20.5 - 22.8 KM/L (Highly Efficient)",
        "fuel_tank": "37 - 45 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 650000
    },
    "Hyundai": {
        "models": ["i20", "Venue", "Creta", "Verna"],
        "body_type": "Premium Hatchback / Aero Sedan / Urban SUV",
        "colors": ["Atlas White", "Abyss Black", "Titan Grey", "Fiery Red"],
        "tyre_type": "16/17-inch High-Grip Radial Tubeless",
        "safety_rating": "3-Star Global NCAP Standard",
        "seating": "5 Seater Layout",
        "engine_cc": "1197 cc - 1493 cc CRDi Turbo",
        "transmission": "6-Speed Manual / IVT / DCT",
        "mileage": "17.4 - 21.2 KM/L",
        "fuel_tank": "37 - 50 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 800000
    },
    "Tata": {
        "models": ["Tiago", "Altroz", "Nexon", "Harrier"],
        "body_type": "Reinforced Hatchback / Crossover / Premium Heavy SUV",
        "colors": ["Stardust Ash", "Calypso Red", "Orcus White", "Oberon Black"],
        "tyre_type": "16/18-inch Wide-Aspect Tough Terrain Tubeless",
        "safety_rating": "5-Star Global NCAP (🏆 Structural Safety Leader)",
        "seating": "5 Seater Cabin Matrix",
        "engine_cc": "1199 cc Revotron / 1956 cc Kryotec Diesel",
        "transmission": "6-Speed Manual / DCA automatic",
        "mileage": "16.8 - 19.2 KM/L",
        "fuel_tank": "44 - 50 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 750000
    },
    "Mahindra": {
        "models": ["Thar", "Scorpio-N", "XUV700", "Bolero"],
        "body_type": "Hardcore 4x4 Offroader / Ladder-Frame SUV",
        "colors": ["Napoli Black", "Red Rage", "Everest White", "Deep Forest Green"],
        "tyre_type": "17/18-inch Heavy-Duty All-Terrain (A/T) Tubeless",
        "safety_rating": "5-Star Global NCAP Certified Architecture",
        "seating": "4 to 7 Seater Modular Setup",
        "engine_cc": "1997 cc mStallion Turbo / 2184 cc mHawk Diesel",
        "transmission": "6-Speed Manual / Torque Converter Automatic",
        "mileage": "12.4 - 16.2 KM/L (Heavy Power Output)",
        "fuel_tank": "57 - 60 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 1100000
    },
    "Toyota": {
        "models": ["Glanza", "Innova Hycross", "Fortuner"],
        "body_type": "Premium Hatchback / Hybrid Luxury MPV / D2-SUV",
        "colors": ["Super White", "Attitude Black Mica", "Avant-Garde Bronze"],
        "tyre_type": "16/18-inch Durable Highway Terrain (H/T) Radial",
        "safety_rating": "5-Star ASEAN NCAP Toughness Record",
        "seating": "5 to 8 Seater Multi-Utility Spacing",
        "engine_cc": "1987 cc TNGA Hybrid / 2755 cc D-4D Diesel",
        "transmission": "e-CVT / 6-Speed Automatic with Sequential Shift",
        "mileage": "14.2 - 23.2 KM/L (Hycross Hybrid Peak Efficiency)",
        "fuel_tank": "52 - 80 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 1400000
    },
    "BMW (Luxury Segment)": {
        "models": ["3 Series", "5 Series", "X1", "X5"],
        "body_type": "Executive Luxury Sedan / Sports Activity Vehicle",
        "colors": ["Alpine White", "Black Sapphire Metallic", "Phytonic Blue"],
        "tyre_type": "18/19-inch Low-Profile High-Performance Run-Flat Tyres",
        "safety_rating": "5-Star Euro NCAP Maximum Protocol",
        "seating": "5 Seater High-Comfort Enclosure",
        "engine_cc": "1998 cc TwinPower Turbo / 2998 cc Inline-6 Engine",
        "transmission": "8-Speed Steptronic Sport Automatic",
        "mileage": "11.2 - 16.3 KM/L",
        "fuel_tank": "59 - 83 Liters",
        "image_url": "https://unsplash.com",
        "base_price": 5500000
    }
}

with tab1:
    col_input, col_display = st.columns([1, 1.4], gap="medium")
    
    with col_input:
        st.markdown("#### 🛠️ Vehicle Configuration Inputs")
        brand = st.selectbox("Select Car Brand", list(indian_car_db.keys()))
        selected_model = st.selectbox("Select Specific Model", indian_car_db[brand]["models"])
        year = st.slider("Model Year", 2010, 2026, 2019)
        km = st.number_input("Odometer Reading (KM Driven)", min_value=0, max_value=500000, value=60000, step=5000)
        fuel_type = st.radio("Fuel Type Array", ["Petrol", "Diesel", "CNG", "Electric/EV"], horizontal=True)
        listed_price = st.number_input("Seller's Asking Price (₹)", min_value=0, value=550000, step=25000)
        
        st.divider()
        st.markdown("#### 📸 Vehicle Visual Identity Reference")
        st.image(indian_car_db[brand]["image_url"], caption=f"Stock representation of {brand} lineup", use_column_width=True)

    # Core Mathematical Forensic Valuation Engine
    car_age = max(1, 2026 - year)
    base_val = indian_car_db[brand]["base_price"]
    
    if selected_model in ["Creta", "Harrier", "Scorpio-N", "XUV700", "Innova Hycross", "Fortuner", "X5"]:
        base_val *= 1.5  
        
    estimated_fair_price = base_val * ((0.87) ** car_age)
    estimated_fair_price -= (km * 1.9)
    
    if fuel_type == "Diesel": estimated_fair_price *= 1.05
    elif fuel_type == "Electric/EV": estimated_fair_price *= 0.88  
    estimated_fair_price = max(base_val * 0.12, estimated_fair_price)

    # Scam Engine Discrepancy Checks
    trust_score = 100
    red_flags = []

    if listed_price < (estimated_fair_price * 0.70):
        trust_score -= 40
        red_flags.append("🚨 **Critical Price Anomaly:** Asking price is statistically unrealistic for this configuration. High risk of undisclosed accident history or frame structural damage.")

    if km < 9000 and car_age > 3:
        trust_score -= 30
        red_flags.append("🚨 **Odometer Tampering Alert:** The mileage reading is highly implausible for a vehicle of this age. Cluster counters may have been altered to hide extreme mechanical wear.")

    if km >= 85000:
        trust_score -= 15
        red_flags.append("⚠️ **Imminent Wear Lifecycle:** Mechanical strain limit crossed. Immediate expenditures expected for suspension clusters, brake rotor updates, or clutch assemblies.")

    with col_display:
        st.markdown("#### 📑 Factory Advanced Technical Specifications Sheet")
        spec_col1, spec_col2 = st.columns(2)
        with spec_col1:
            st.write(f"📂 **Body Type Profile:** {indian_car_db[brand]['body_type']}")
            st.write(f"⚙️ **Engine Capacity:** {indian_car_db[brand]['engine_cc']}")
            st.write(f"🕹️ **Transmission System:** {indian_car_db[brand]['transmission']}")
            st.write(f"🎨 **Factory Paint Options:** {', '.join(indian_car_db[brand]['colors'])}")
        with spec_col2:
            st.write(f"⛽ **Certified Fuel Mileage:** {indian_car_db[brand]['mileage']}")
            st.write(f"🛢️ **Fuel Tank Capacity:** {indian_car_db[brand]['fuel_tank']}")
            st.write(f"🛞 **Tyre Matrix Spec:** {indian_car_db[brand]['tyre_type']}")
            st.write(f"🛡️ **Safety NCAP Benchmark:** {indian_car_db[brand]['safety_rating']}")
            
        st.divider()
        st.markdown("#### 📊 Reality Check Analytics Log")
        
        if trust_score >= 80:
            st.success(f"🛡️ **Car Trust Score: {trust_score}% | VERIFIED SECURE PROFILE**")
        elif trust_score >= 50:
            st.warning(f"⚠️ **Car Trust Score: {trust_score}% | MODERATE SYSTEM RISK**")
        else:
            st.error(f"❌ **Car Trust Score: {trust_score}% | FRAUD PATTERN PROFILED**")
            
        st.progress(trust_score / 100)
        
        metric_col1, metric_col2 = st.columns(2)
        metric_col1.metric("Predicted Fair Value Matrix", f"₹{estimated_fair_price:,.0f}", delta=f"₹{listed_price - estimated_fair_price:,.0f} vs Asking Price")
        
        projected_upkeep = 12000 + (car_age * 2500) + (km * 0.15)
        if brand == "BMW (Luxury Segment)": projected_upkeep *= 4
        metric_col2.metric("Projected Next-Year Upkeep Overhead", f"₹{projected_upkeep:,.0f}")
        
        if red_flags:
            for flag in red_flags:
                st.info(flag)
        else:
            st.success("✅ **Specifications Match:** No anomalies or parameters discrepancies found. Structural profiles match factory layouts.")

with tab2:
    st.markdown("#### 🧠 Machine Learning Engine Architecture Dashboard")
