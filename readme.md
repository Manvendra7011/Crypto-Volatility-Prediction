# Cryptocurrency Volatility Prediction System

An end-to-end machine learning project that predicts cryptocurrency volatility using historical market data and exposes predictions via a REST API.

---

## 📌 Project Overview

Cryptocurrency markets are highly volatile, making risk management and informed decision-making difficult for traders and investors. This project aims to predict short-term cryptocurrency volatility using historical OHLC price data, trading volume, and market capitalization.

The solution covers the complete machine learning lifecycle:
- Data preprocessing and feature engineering
- Exploratory Data Analysis (EDA)
- Model training and hyperparameter tuning
- Model evaluation
- Model deployment using a Flask REST API
- Interactive API testing using Swagger UI

---

## 🧠 Problem Statement

Volatility represents the degree of variation in asset prices over time. Accurately predicting volatility helps:
- Traders manage risk
- Investors optimize portfolios
- Institutions anticipate market instability

The goal is to build a machine learning model that predicts volatility levels based on historical cryptocurrency market data.

---

## 📊 Dataset Description

The dataset contains daily historical data for multiple cryptocurrencies.

**Key Columns:**
- crypto_name
- date
- open
- high
- low
- close
- volume
- marketCap

The dataset includes records for more than 50 cryptocurrencies across multiple years.

---

## 🛠️ Feature Engineering

The following features were engineered to capture market dynamics:

- Daily Return
- Rolling Volatility (14-day window)
- Rolling Mean of Daily Return (7-day window)
- High–Low Price Range
- Lagged Volatility

Feature engineering logic is implemented in a reusable Python module and is shared between training and inference to avoid training–serving skew.

---

## 🤖 Model Training

Multiple regression models were evaluated:
- Linear Regression
- Random Forest Regressor
- AdaBoost Regressor
- Gradient Boosting Regressor

**Final Model Selected:**  
Gradient Boosting Regressor

---

## 🔍 Model Evaluation

The model was evaluated using a time-series aware train–test split.

**Evaluation Metrics:**
- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

The final model demonstrated strong predictive performance on unseen data.

---

## 🚀 Model Deployment

The trained model is deployed using a Flask REST API.

### Available API Endpoints

| Endpoint | Method | Description |
|--------|--------|------------|
| `/` | GET | Home route |
| `/health` | GET | Health check |
| `/predict` | POST | Predict volatility from raw CSV |
| `/metrics` | GET | Model evaluation metrics |
| `/apidocs` | GET | Swagger UI |

### `/predict` Endpoint
- Accepts raw CSV file upload
- Requires `crypto_name` as query parameter
- Performs feature engineering internally
- Returns predicted volatility values in JSON format

Swagger UI allows interactive testing directly from the browser without Postman.

---

## 🧩 Project Structure

crypto-volatility-prediction/
│
├── app/
│ ├── app.py
│ └── requirements.txt
│
├── src/
│ ├── init.py
│ └── features.py
│
├── data/
│ ├── raw/
│ │ └── dataset.csv
│ └── processed/
│
├── models/
│ └── crypto_volatility_model.pkl
│
├── notebooks/
│ ├── 01_data_loading.ipynb
│ ├── 02_eda.ipynb
│ ├── 03_feature_engineering.ipynb
│ ├── 04_train_test_split.ipynb
│ └── 05_model_training.ipynb
│
├── reports/
│ ├── EDA_Report.md
│ ├── HLD.md
│ ├── LLD.md
│ └── Final_Report.md
│
├── README.md
└── .gitignore


---

## ▶️ How to Run the Application

### 1. Create a virtual environment
python -m venv .venv

### 2. Activate the environment
.venv\scripts\activate

### 3. Install Dependencies
pip install -r app/requirements.txt

### 4. Run the Flask App
python -m app.app

### 5. Acess Swagger UI
open (http://127.0.0.1:5000/apidocs) in browser

---

### 🧪 Testing the API

Use Swagger UI to:

Upload raw CSV file

Provide cryptocurrency name

Execute prediction request

View JSON response

---

### 📈 Key Insights

Volatility shows strong clustering behavior

Rolling statistical features significantly improve prediction accuracy

Tree-based ensemble models perform well on financial time-series data

Time-series-aware validation is essential for reliable evaluation

---

### 🔮 Future Enhancements

Real-time data ingestion

Support for deep learning models (LSTM)

Automated retraining pipeline

Visualization dashboard

Cloud deployment

---

### 🏁 Conclusion

This project demonstrates a complete, production-oriented machine learning system for cryptocurrency volatility prediction. It follows best practices in data science, model deployment, and API design, making it suitable for real-world use cases and further extension.

---


