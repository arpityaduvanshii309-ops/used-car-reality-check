# 🏎️ CarSure AI

### Smart Used-Car Valuation & Risk Detection Platform

CarSure AI is a machine learning-powered automotive platform that estimates used-car resale prices and detects potential pricing and mileage anomalies.

## Features

- Premium automotive website interface
- Machine learning price prediction
- Random Forest Regression
- Used-car price comparison
- Vehicle risk detection
- Maintenance cost estimation
- Interactive analytics dashboard
- CSV valuation report download

## Technology

- Python
- Streamlit
- Scikit-learn
- Random Forest
- Pandas
- NumPy
- Plotly

## Project Structure

```text
used-car-reality-check/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── cars.csv
│
└── models/
    ├── car_price_model.pkl
    └── metrics.pkl
```

## Installation

```bash
git clone YOUR_REPOSITORY_URL
cd used-car-reality-check

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python train_model.py

streamlit run app.py
```

## Machine Learning

Algorithm: Random Forest Regression

Training split: 80%

Testing split: 20%

Preprocessing: One Hot Encoding

Prediction target: Used-car selling price.

## Dataset

The initial dataset is synthetically generated for demonstration.

It must be replaced with verified Indian used-car market data before making real-world accuracy claims.

## Deployment

Deploy using Streamlit Community Cloud.

https://share.streamlit.io/

## Disclaimer

CarSure AI provides indicative price estimates only. It does not certify vehicle condition, accident history, ownership or legal status.

## Project Status

Hackathon Prototype / Under Development
