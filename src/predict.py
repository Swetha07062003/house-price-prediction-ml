# src/predict.py

import joblib
import pandas as pd

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("models/house_price_model.pkl")

# -----------------------------
# Encoding Mapping
# -----------------------------
furnishing_map = {
    "furnished": 0,
    "semi-furnished": 1,
    "unfurnished": 2
}

location_map = {
    "rural": 0,
    "suburban": 1,
    "urban": 2
}

# -----------------------------
# User Input
# -----------------------------
data = {
    "area": [1500],
    "bedrooms": [3],
    "bathrooms": [2],
    "floors": [1],
    "age": [5],
    "parking": [1],
    "furnishing": [furnishing_map["semi-furnished"]],
    "location": [location_map["urban"]]
}

# Convert to DataFrame
input_df = pd.DataFrame(data)

# -----------------------------
# Prediction
# -----------------------------
prediction = model.predict(input_df)

print("🏠 Predicted House Price:", int(prediction[0]))