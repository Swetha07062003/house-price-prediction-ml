# src/train.py

import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("data/housing.csv")

# -----------------------------
# Encode Categorical Features
# -----------------------------
le_furnishing = LabelEncoder()
le_location = LabelEncoder()

df["furnishing"] = le_furnishing.fit_transform(df["furnishing"])
df["location"] = le_location.fit_transform(df["location"])

# -----------------------------
# Features & Target
# -----------------------------
X = df.drop("price", axis=1)
y = df["price"]

# -----------------------------
# Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Models
# -----------------------------
lr = LinearRegression()
rf = RandomForestRegressor(random_state=42)

# -----------------------------
# Train Models
# -----------------------------
lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

# -----------------------------
# Predictions
# -----------------------------
lr_pred = lr.predict(X_test)
rf_pred = rf.predict(X_test)

# -----------------------------
# Evaluation Function
# -----------------------------
def evaluate(y_true, y_pred):
    print("MAE:", mean_absolute_error(y_true, y_pred))
    print("RMSE:", np.sqrt(mean_squared_error(y_true, y_pred)))
    print("R2:", r2_score(y_true, y_pred))
    print("------------------------")

# -----------------------------
# Results
# -----------------------------
print("Linear Regression Results")
evaluate(y_test, lr_pred)

print("Random Forest Results")
evaluate(y_test, rf_pred)

# -----------------------------
# Visualization (Actual vs Predicted)
# -----------------------------
plt.figure()
plt.scatter(y_test, lr_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted (Linear Regression)")
plt.savefig("images/actual_vs_predicted.png")

# -----------------------------
# Save Best Model
# -----------------------------
joblib.dump(lr, "models/house_price_model.pkl")

print("✅ Model saved successfully!")