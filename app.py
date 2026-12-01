import os
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

os.makedirs("models", exist_ok=True)
os.makedirs("data", exist_ok=True)

np.random.seed(42)

# Demo vehicle database
vehicles = {
    "Maruti": {
        "Swift": 750000,
        "Baleno": 850000,
        "Brezza": 1100000,
        "Ertiga": 1200000
    },
    "Hyundai": {
        "i20": 950000,
        "Venue": 1100000,
        "Creta": 1600000,
        "Verna": 1500000
    },
    "Tata": {
        "Tiago": 700000,
        "Altroz": 850000,
        "Nexon": 1300000,
        "Harrier": 2000000
    },
    "Mahindra": {
        "Thar": 1700000,
        "Scorpio-N": 1900000,
        "XUV700": 2200000,
        "Bolero": 1100000
    },
    "Toyota": {
        "Glanza": 850000,
        "Innova Hycross": 2400000,
        "Fortuner": 4500000
    }
}

fuels = ["Petrol", "Diesel", "CNG", "Electric"]
transmissions = ["Manual", "Automatic"]
owners = ["First", "Second", "Third"]
cities = ["Delhi", "Mumbai", "Lucknow", "Chandigarh", "Bangalore"]

rows = []

# Generate demo training data
for _ in range(4000):

    brand = np.random.choice(list(vehicles.keys()))

    model = np.random.choice(list(vehicles[brand].keys()))

    base_price = vehicles[brand][model]

    year = np.random.randint(2012, 2026)

    age = 2026 - year

    km = np.random.randint(5000, 180000)

    fuel = np.random.choice(fuels)

    transmission = np.random.choice(transmissions)

    owner = np.random.choice(owners)

    city = np.random.choice(cities)

    depreciation = 0.88 ** age

    mileage_factor = max(0.65, 1 - (km / 250000))

    owner_factor = {
        "First": 1.0,
        "Second": 0.92,
        "Third": 0.84
    }[owner]

    fuel_factor = {
        "Petrol": 1.0,
        "Diesel": 1.05,
        "CNG": 0.92,
        "Electric": 0.95
    }[fuel]

    transmission_factor = {
        "Manual": 1.0,
        "Automatic": 1.04
    }[transmission]

    city_factor = {
        "Delhi": 1.02,
        "Mumbai": 1.03,
        "Lucknow": 0.97,
        "Chandigarh": 0.99,
        "Bangalore": 1.02
    }[city]

    noise = np.random.uniform(0.90, 1.10)

    price = (
        base_price
        * depreciation
        * mileage_factor
        * owner_factor
        * fuel_factor
        * transmission_factor
        * city_factor
        * noise
    )

    price = max(50000, price)

    rows.append([
        brand, model, year, km, fuel,
        transmission, owner, city, round(price)
    ])

columns = [
    "brand", "model", "year", "km_driven",
    "fuel", "transmission", "owner", "city",
    "selling_price"
]

df = pd.DataFrame(rows, columns=columns)

df.to_csv("data/cars.csv", index=False)

# Prepare ML features
X = df.drop("selling_price", axis=1)
y = df["selling_price"]

categorical = [
    "brand", "model", "fuel",
    "transmission", "owner", "city"
]

numerical = ["year", "km_driven"]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ("num", "passthrough", numerical)
])

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", RandomForestRegressor(
        n_estimators=150,
        max_depth=18,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training ML model...")

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

joblib.dump(pipeline, "models/car_price_model.pkl")

print("\nMODEL TRAINING COMPLETE")
print("----------------------")
print(f"Training records: {len(X_train)}")
print(f"Testing records: {len(X_test)}")
print(f"MAE: Rs. {mae:,.0f}")
print(f"R2 Score: {r2:.3f}")
print("Model saved successfully!")
