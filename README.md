# 🤖 House Price Prediction using Machine Learning

## 📌 Project Overview
This is a Machine Learning project that predicts house prices based on various property features such as area, number of bedrooms, location, and other attributes.

The project demonstrates how real estate platforms and financial institutions use data-driven models to estimate property values.

---

## 🚀 Problem Statement
Estimating house prices manually can be inaccurate and inconsistent due to multiple influencing factors.

This project solves the problem by:
- Using structured housing data
- Applying regression-based machine learning models
- Generating accurate price predictions

---

## 💡 Solution
Built an end-to-end Machine Learning pipeline that:
- Generates housing data
- Performs Exploratory Data Analysis (EDA)
- Trains regression models
- Evaluates performance
- Predicts house prices for new inputs

---

## 🛠️ Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Git & GitHub

---

## 📊 Features Used
- Area (sq ft)
- Bedrooms
- Bathrooms
- Floors
- Age of property
- Parking availability
- Furnishing status
- Location (Urban / Suburban / Rural)

---

## 🤖 Machine Learning Models
- Linear Regression
- Random Forest Regressor

---

## 📈 Model Evaluation
Models were evaluated using:
- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

### 🔥 Results
- Linear Regression performed best due to linear data pattern
- Achieved R² Score ≈ 0.99

---

## 📊 Visualizations

### 🔥 Correlation Heatmap
![Heatmap](images/heatmap.png)

### 📉 Data Distribution
![Histograms](images/histograms.png)

### 📊 Feature Relationships
![Pairplot](images/pairplot.png)

### 📈 Actual vs Predicted Prices
![Actual vs Predicted](images/actual_vs_predicted.png)

---
## ⚙️ Project Structure

```
House-Price-Prediction/
│
├── data/               # Dataset (generated or real)
├── images/             # Saved graphs (heatmap, histograms, etc.)
├── models/             # Trained ML model (.pkl file)
├── notebooks/          # EDA scripts (eda.py)
├── src/                # Core ML code
│   ├── train.py        # Model training
│   ├── predict.py      # Prediction script
│   ├── preprocess.py   # Data preprocessing
│
├── main.py             # Entry point (optional)
├── requirements.txt    # Dependencies
├── setup_project.py    # Auto project generator
└── README.md           # Project documentation
```

---

## ▶️ How to Run the Project

### 1. Generate Dataset
python data/generate_data.py

### 2. Run EDA
python notebooks/eda.py

### 3. Train Model
python src/train.py

### 4. Predict Price
python src/predict.py

---

## 🧪 Sample Prediction

Input:
- Area = 1500 sq ft
- Bedrooms = 3
- Bathrooms = 2
- Location = Urban

Output:
- Predicted Price ≈ ₹6,800,000 (approx)

---

## 🎯 Learning Outcomes
- Understanding regression problems
- Data preprocessing
- Feature engineering
- Model training and evaluation
- Handling categorical variables
- Building prediction systems

---

## 🌍 Industry Relevance
This system is widely used in:
- Real estate platforms
- Banking and loan valuation
- Property investment analysis
- Pricing recommendation systems

---

## 🚀 Future Improvements
- Use real-world datasets
- Add XGBoost model
- Build FastAPI backend
- Create web dashboard
- Add model explainability (SHAP)

---

## 👩‍💻 Author
Swetha K

---

