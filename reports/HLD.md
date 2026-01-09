# High-Level Design (HLD)
## Cryptocurrency Volatility Prediction System

---

## 1. Overview

The Cryptocurrency Volatility Prediction System is an end-to-end machine learning application designed to predict volatility levels of cryptocurrencies based on historical market data. The system uses historical OHLC (Open, High, Low, Close) prices, trading volume, and market capitalization to generate short-term volatility forecasts.

The solution follows a modular and production-oriented design, separating data processing, model training, and model serving components.

---

## 2. System Architecture

The system consists of the following major components:

1. Data Layer  
2. Feature Engineering Layer  
3. Model Training Layer  
4. Model Persistence Layer  
5. API Layer (Model Inference)  
6. Documentation & Visualization Layer  

---

## 3. Architecture Diagram (Logical)

              OFFLINE (Training Phase)
------------------------------------------------
Raw Historical CSV
        |
        v
Feature Engineering (features.py)
        |
        v
Processed Dataset
        |
        v
Gradient Boosting Regressor
        |
        v
Saved Model + Features + Metrics (joblib)


              ONLINE (Inference Phase)
------------------------------------------------
User / Swagger UI
        |
        v
Flask API (/predict)
        |
        v
Feature Engineering (features.py)
        |
        v
Loaded Joblib Model
        |
        v
Volatility Predictions (JSON Response)

## 4. Component Description

### 4.1 Data Layer
- Stores raw cryptocurrency market data.
- Input format: CSV file containing OHLC prices, volume, market capitalization, and crypto name.
- Located in: `data/raw/`

---

### 4.2 Feature Engineering Layer
- Implemented as a reusable Python module (`features.py`).
- Responsible for:
  - Daily return calculation
  - Rolling volatility estimation
  - Rolling mean calculation
  - High–Low price range computation
  - Lag-based feature generation
- Ensures identical preprocessing during training and inference.

---

### 4.3 Model Training Layer
- Implemented using Jupyter notebooks for experimentation.
- Multiple regression models evaluated.
- Gradient Boosting Regressor selected based on performance.
- Hyperparameter tuning performed using GridSearchCV with TimeSeriesSplit.

---

### 4.4 Model Persistence Layer
- Final trained model, feature order, and evaluation metrics are saved using `joblib`.
- Enables reproducible inference without retraining.

---

### 4.5 API Layer (Flask)
- RESTful API built using Flask.
- Endpoints:
  - `/` – Home route
  - `/health` – Service health check
  - `/predict` – Volatility prediction from raw CSV input
  - `/metrics` – Model evaluation metrics
- Swagger UI integrated for interactive testing.

---

### 4.6 Documentation & Visualization Layer
- Swagger UI (`/apidocs`) provides interactive API documentation.
- Project documentation includes:
  - EDA Report
  - HLD
  - LLD
  - Final Report
  - README

---

## 5. Design Principles Followed

- Modularity: Clear separation of concerns.
- Reusability: Shared feature engineering logic.
- Scalability: Easy extension to additional cryptocurrencies.
- Maintainability: Clean folder structure and documented APIs.
- Reproducibility: Fixed feature order and saved evaluation metrics.

---

## 6. Technology Stack

- Programming Language: Python
- Data Processing: Pandas, NumPy
- Machine Learning: Scikit-learn
- Model Serving: Flask
- API Documentation: Swagger (Flasgger)
- Model Persistence: Joblib

---

## 7. Conclusion

The system design ensures a smooth transition from experimentation to deployment, making the solution suitable for real-world use cases such as risk management and market analysis.
