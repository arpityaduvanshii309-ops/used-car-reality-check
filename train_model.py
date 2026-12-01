import os
import random
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

random.seed(42)
np.random.seed(42)

os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)

CURRENT_YEAR = 2026

CARS = {
    "Maruti": {
        "Swift": 750000,
        "Baleno": 900000,
        "Brezza": 1200000,
        "Ertiga": 1300000
    },
    "Hyundai": {
        "i20": 950000,
        "Venue": 1200000,
        "Creta": 1700000,
        "Verna": 1600000
    },
    "Tata": {
        "Tiago": 700000,
        "Altroz": 900000,
        "Nexon": 1300000,
        "Harrier": 2200000
    },
    "Mahindra": {
        "Thar": 1800000,
        "Scorpio-N": 2000000,
        "XUV700": 2400000,
        "Bolero": 1100000
    },
    "Toyota": {
        "Glanza": 850000,
        "Innova Hycross": 2500000,
        "Fortuner": 4500000
    }
}

FUEL_TYPES = ["Petrol", "Diesel", "CNG", "Electric"]
TRANSMISSIONS = ["Manual", "Automatic"]
OWNERS = ["First", "Second", "Third"]
CITIES = ["Delhi", "Mumbai", "Lucknow", "Chandigarh", "Bangalore"]

rows = []

# Generate demonstration training records
for _ in range(5000):

    brand = random.choice(list(CARS.keys()))
    model = random.choice(list(CARS[brand].keys()))

    year = random.randint(2012, CURRENT_YEAR)
    km = random.randint(5000, 200000)

    fuel = random.choice(FUEL_TYPES)
    transmission = random.choice(TRANSMISSIONS)
    owner = random.choice(OWNERS)
    city = random.choice(CITIES)

    base_price = CARS[brand][model]

    age = CURRENT_YEAR - year

    depreciation = (0.88 ** age)

    mileage_deduction = km * random.uniform(1.0, 2.0)

    fuel_factor = {
        "Petrol": 1.0,
        "Diesel": 1.04,
        "CNG": 0.94,
        "Electric": 0.92
    }[fuel]

    transmission_factor = (
        1.05 if transmission == "Automatic" else 1.0
    )

    owner_factor = {
        "First": 1.0,
        "Second": 0.91,
        "Third": 0.82
    }[owner]

    noise = random.uniform(0.92, 1.08)

    selling_price = (
        base_price
        * depreciation
        * fuel_factor
        * transmission_factor
        * owner_factor
        * noise
        - mileage_deduction
    )

    selling_price = max(50000, selling_price)

    rows.append({
        "brand": brand,
        "model": model,
        "year": year,
        "km_driven": km,
        "fuel": fuel,
        "transmission": transmission,
        "owner": owner,
        "city": city,
        "selling_price": round(selling_price)
    })

df = pd.DataFrame(rows)

df.to_csv("data/cars.csv", index=False)

FEATURES = [
    "brand",
    "model",
    "year",
    "km_driven",
    "fuel",
    "transmission",
    "owner",
    "city"
]

TARGET = "selling_price"

X = df[FEATURES]
y = df[TARGET]

categorical_features = [
    "brand", "model", "fuel",
    "transmission", "owner", "city"
]

numerical_features = [
    "year", "km_driven"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numerical",
            "passthrough",
            numerical_features
        )
    ]
)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    (
        "regressor",
        RandomForestRegressor(
            n_estimators=150,
            max_depth=18,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
    )
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

joblib.dump(
    pipeline,
    "models/car_price_model.pkl"
)

joblib.dump(
    {
        "MAE": float(mae),
        "R2": float(r2),
        "training_records": len(X_train),
        "testing_records": len(X_test),
        "dataset_type": "Synthetic demonstration data"
    },
    "models/metrics.pkl"
)

print("MODEL TRAINED SUCCESSFULLY")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))
print("Model saved successfully.")
