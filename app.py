import streamlit as st

# 1. Hyper-Engine Cyberpunk Layout Initialization
st.set_page_config(page_title="Used-Car Reality Check AI", page_icon="🏎️", layout="wide")

# Force-Injecting Custom CSS with Zero Python Indentation Constraints
st.markdown("""
<style>
[data-testid="stAppViewContainer"], [data-testid="stHeader"], .main {
    background: linear-gradient(135deg, #050614 0%, #0a0f2b 50%, #040616 100%) !important;
}
.hud-title {
    text-align: center;
    color: #3b82f6;
    font-size: 38px;
    font-weight: bold;
    text-shadow: 0 0 20px #3b82f6;
    margin-bottom: 2px;
}
.hud-sub {
    text-align: center;
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 25px;
}
.cyber-card {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid #3b82f6;
    box-shadow: 0 0 15px rgba(59, 130, 246, 0.3);
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 15px;
    color: #e2e8f0;
}
.metric-val {
    color: #3b82f6;
    font-size: 28px;
    font-weight: bold;
    text-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
}
.upkeep-val {
    color: #10b981;
    font-size: 28px;
    font-weight: bold;
    text-shadow: 0 0 10px rgba(16, 185, 129, 0.5);
}
.spec-line {
    padding: 6px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='hud-title'>🏎️ AUTOMATED VEHICLE REALITY INSPECTOR</div>", unsafe_allow_html=True)
st.markdown("<div class='hud-sub'>Live Forensic Telemetry Analysis & Neural Valuation Architecture</div>", unsafe_allow_html=True)

# Comprehensive Technical Core Indian Car Specs Data Network
indian_car_db = {
    "Maruti Suzuki": {
        "models": ["Swift", "Baleno", "Brezza", "Ertiga"],
        "body_type": "Hatchback / MPV Crossover Layout",
        "engine_cc": "1197 cc - 1462 cc K-Series Engine",
        "transmission": "5-Speed Manual Framework / AMT",
        "mileage": "20.5 - 22.8 KM/L (Optimum Efficiency)",
        "fuel_tank": "37 - 45 Liters Capacity",
        "tyre_type": "15/16-inch Radial Tubeless Alloys",
        "safety_rating": "3-Star Global NCAP Rating",
        "colors": "Pearl Arctic White, Nexa Blue, Opulent Red",
        "image_url": "https://unsplash.com",
        "base_price": 650000
    },
    "Hyundai": {
        "models": ["i20", "Venue", "Creta", "Verna"],
        "body_type": "Premium Hatchback / Aero Sedan / Urban SUV",
        "engine_cc": "1197 cc Kappa / 1493 cc Diesel Turbo",
        "transmission": "6-Speed Manual / Smart IVT / DCT",
        "mileage": "17.4 - 21.2 KM/L High Output",
        "fuel_tank": "37 - 50 Liters Tank Size",
        "tyre_type": "16/17-inch High-Grip Silica Radial",
        "safety_rating": "3-Star Global NCAP Profile Assured",
        "colors": "Atlas Polar White, Abyss Black, Fiery Red",
        "image_url": "https://unsplash.com",
        "base_price": 800000
    },
    "Tata": {
        "models": ["Tiago", "Altroz", "Nexon", "Harrier"],
        "body_type": "Reinforced Hatchback / Heavy Premium SUV",
        "engine_cc": "1199 cc Revotron / 1956 cc Turbo Diesel",
        "transmission": "6-Speed Manual / DCA Shift Framework",
        "mileage": "16.8 - 19.2 KM/L Heavy Shell Variant",
        "fuel_tank": "44 - 50 Liters Safety Block",
        "tyre_type": "16/18-inch Wide Aspect Tough Terrain",
        "safety_rating": "5-Star Global NCAP (🏆 Safety Leader)",
        "colors": "Stardust Ash Grey, Oberon Midnight Black",
        "image_url": "https://unsplash.com",
        "base_price": 750000
    },
    "Mahindra": {
        "models": ["Thar", "Scorpio-N", "XUV700", "Bolero"],
        "body_type": "Ladder-Frame SUV / Hardcore 4x4 Module",
        "engine_cc": "1997 cc mStallion / 2184 cc mHawk Diesel",
        "transmission": "6-Speed Heavy Duty Manual / Automatic",
        "mileage": "12.4 - 16.2 KM/L High Torque",
        "fuel_tank": "57 - 60 Liters Extended Bounds",
        "tyre_type": "17/18-inch Heavy Duty Thick Wall AT",
        "safety_rating": "5-Star Global NCAP Architecture",
        "colors": "Napoli Carbon Black, Red Rage, Deep Forest Green",
        "image_url": "https://unsplash.com",
        "base_price": 1100000
    },
    "Toyota": {
        "models": ["Glanza", "Innova Hycross", "Fortuner"],
        "body_type": "Premium Utility Crossover / Hybrid Luxury MPV",
        "engine_cc": "1987 cc TNGA Hybrid / 2755 cc Diesel",
        "transmission": "Intelligent e-CVT / 6-Speed Sequential Shift",
        "mileage": "14.2 - 23.2 KM/L (Hycross Hybrid Peak)",
        "fuel_tank": "52 - 80 Liters Utility Cell",
        "tyre_type": "16/18-inch Highway Terrain Radial",
        "safety_rating": "5-Star ASEAN NCAP Toughness Matrix",
        "colors": "Super White, Attitude Black, Avant-Garde Bronze",
        "image_url": "https://unsplash.com",
        "base_price": 1400000
    },
    "BMW (Luxury Segment)": {
        "models": ["3 Series", "5 Series", "X1", "X5"],
        "body_type": "Executive Luxury Sedan / Monocoque SAV",
        "engine_cc": "1998 cc TwinPower / 2998 cc Inline-6 Engine",
        "transmission": "8-Speed Steptronic Sport Automatic",
        "mileage": "11.2 - 16.3 KM/L Performance Matrix",
        "fuel_tank": "59 - 83 Liters High Pressure Cell",
        "tyre_type": "18/19-inch Low-Profile Performance Run-Flat",
        "safety_rating": "5-Star Euro NCAP Maximum Protocol",
        "colors": "Alpine Mineral White, Black Sapphire, Phytonic Blue",
        "image_url": "https://unsplash.com",
        "base_price": 5500000
    }
}

# Linear Execution Blocks with NO nested python conditional formatting loops
brand = st.selectbox("Select Car Brand Link Matrix", list(indian_car_db.keys()))
selected_model = st.selectbox("Select Target Model Variant", indian_car_db[brand]["models"])
year = st.slider("Model Manufacturing Year Telemetry", 2010, 2026, 2019)
km = st.number_input("Odometer Counter (Total KM Run)", min_value=0, max_value=500000, value=60000, step=5000)
fuel_type = st.radio("Fuel Array Framework Matrix Selector", ["Petrol", "Diesel", "CNG", "Electric/EV"], horizontal=True)
listed_price = st.number_input("Asking Market Listing Price Core (₹)", min_value=0, value=550000, step=25000)

st.divider()

# Core Hardware/Depreciation Math Computation Algorithms
car_age = max(1, 2026 - year)
base_val = indian_car_db[brand]["base_price"]
if selected_model in ["Creta", "Harrier", "Scorpio-N", "XUV700", "Innova Hycross", "Fortuner", "X5"]:
    base_val *= 1.5

estimated_fair_price = base_val * ((0.87) ** car_age) - (km * 1.9)
if fuel_type == "Diesel": estimated_fair_price *= 1.05
elif fuel_type == "Electric/EV": estimated_fair_price *= 0.88
estimated_fair_price = max(base_val * 0.12, estimated_fair_price)
projected_upkeep_val = 12000 + (car_age * 2500) + (km * 0.15)
if brand == "BMW (Luxury Segment)": projected_upkeep_val *= 3.5

# Advanced UI Matrix Rendering Output Layout
st.markdown("### 📊 Forensic Diagnostic Analytics Engine")

col_metric1, col_metric2 = st.columns(2)
col_metric1.markdown(f"<div class='cyber-card'>💵 Estimated Target Fair Value<br><span class='metric-val'>₹{estimated_fair_price:,.0f}</span></div>", unsafe_allow_html=True)
col_metric2.markdown(f"<div class='cyber-card'>🔧 Projected Annual Maintenance<br><span class='upkeep-val'>₹{projected_upkeep_val:,.0f}</span></div>", unsafe_allow_html=True)

st.write("")

col_img, col_specs = st.columns([1.1, 1.3], gap="large")
col_img.image(indian_car_db[brand]["image_url"], caption=f"Neural Verification Node: Real-time {brand} Rendering", use_column_width=True)

# Direct HTML mapping for the entire specifications card
col_specs.markdown(f"""
<div class='cyber-card' style='border-color: #6366f1;'>
    <h3 style='color:#6366f1; margin-top:0;'>📑 Factory Specifications Sheet</h3>
    <div class='spec-line'>📂 <b>Body Architecture Profile:</b> {indian_car_db[brand]['body_type']}</div>
    <div class='spec-line'>⚙️ <b>Engine Displacement Blocks:</b> {indian_car_db[brand]['engine_cc']}</div>
    <div class='spec-line'>🕹️ <b>Transmission Matrix:</b> {indian_car_db[brand]['transmission']}</div>
    <div class='spec-line'> Certified Safe Fuel Mileage:</b> {indian_car_db[brand]['mileage']}</div>
    <div class='spec-line'>🛢️ <b>Fuel Tank Storage Bounds:</b> {indian_car_db[brand]['fuel_tank']}</div>
    <div class='spec-line'>🛞 <b>Tyre Framework Structural Layer:</b> {indian_car_db[brand]['tyre_type']}</div>
    <div class='spec-line'>🛡️ <b>Safety NCAP Structural Rating:</b> {indian_car_db[brand]['safety_rating']}</div>
    <div class='spec-line'>🎨 <b>Available Factory Paint Options:</b> {indian_car_db[brand]['colors']}</div>
</div>
""", unsafe_allow_html=True)

st.divider()

# Flat Scam Checks Output (No indentation blocks to cause compile crash)
st.markdown("### 🚨 Scam Detection Logs")
if listed_price < (estimated_fair_price * 0.70):
    st.error("🚨 **Critical Price Anomaly Detected:** Asking price is suspiciously below statistical market bounds. High probability of undisclosed major accidents or token deposit fraud schemes.")
if km < 9000 and car_age > 3:
    st.warning("🚨 **Odometer Tampering Hazard:** Mileage metric is extremely low for a vehicle of this age threshold. High probability of dashboard counter manipulation.")
if km >= 85000:
    st.info("⚠️ **Imminent Wear Lifecycle Approaching:** Vehicle has crossed major stress benchmarks. Immediate financial outlays expected for critical mechanical updates.")
