# AUTOMATIC FIRST-TIME MODEL TRAINING

if (
    not os.path.exists("models/car_price_model.pkl")
    or not os.path.exists("data/cars.csv")
):
    import train_model
