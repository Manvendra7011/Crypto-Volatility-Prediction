# Low-Level Design (LLD)
## Cryptocurrency Volatility Prediction System

---

## 1. Introduction

This document describes the detailed implementation of each component in the Cryptocurrency Volatility Prediction System. It explains module responsibilities, internal workflows, API behavior, and data flow.

---

## 2. Module Breakdown

### 2.1 Data Ingestion Module

**Location:**  
data/raw/

**Description:**  
Stores historical cryptocurrency market data in CSV format. This data acts as the primary input for both training and inference pipelines.

**Input Columns:**
- crypto_name  
- date  
- open  
- high  
- low  
- close  
- volume  
- marketCap  

---

### 2.2 Feature Engineering Module

**Location:**  
src/features.py

**Primary Function:**  
engineer_features(df: DataFrame) → DataFrame

**Responsibilities:**
- Convert date column to datetime format  
- Sort data by crypto_name and date  
- Compute daily returns  
- Calculate rolling volatility using a 14-day window  
- Calculate rolling mean of daily returns using a 7-day window  
- Compute high–low price range  
- Generate lagged volatility feature  
- Handle infinite values and missing data  
- Return a cleaned and model-ready DataFrame  

**Design Decision:**  
The same feature engineering logic is reused during both training and inference to ensure consistency and prevent training–serving skew.

---

### 2.3 Model Training Module

**Location:**  
notebooks/

**Notebooks Used:**
- 01_data_loading.ipynb  
- 02_eda.ipynb  
- 03_feature_engineering.ipynb  
- 04_train_test_split.ipynb  
- 05_model_training.ipynb  

**Responsibilities:**
- Perform exploratory data analysis  
- Engineer features  
- Split time-series data using chronological order  
- Train multiple regression models  
- Perform hyperparameter tuning using GridSearchCV with TimeSeriesSplit  
- Select the best-performing model based on evaluation metrics  

**Final Model Selected:**  
Gradient Boosting Regressor

---

### 2.4 Model Persistence Module

**Location:**  
models/

**File:**  
crypto_volatility_model.pkl

**Saved Objects:**
- Trained machine learning model  
- Ordered list of feature names  
- Model evaluation metrics (R², MAE, RMSE)  

**Purpose:**  
Ensures reproducibility and enforces feature consistency during inference.

---

### 2.5 API Layer (Flask Application)

**Location:**  
app/app.py

**Framework:**  
Flask

---

#### 2.5.1 API Endpoints

**`/` (GET)**  
- Displays API information and available endpoints.

**`/health` (GET)**  
- Returns service health status.

**`/predict` (POST)**  

**Inputs:**
- Raw CSV file (multipart/form-data)  
- Query parameter: crypto_name  

**Processing Steps:**
1. Validate request parameters and CSV structure  
2. Apply feature engineering  
3. Filter data for the selected cryptocurrency  
4. Enforce feature order using saved feature list  
5. Generate volatility predictions using the trained model  

**Output:**
- JSON response containing:
  - crypto_name  
  - number of predictions  
  - latest predicted volatility  
  - full list of predictions  

**`/metrics` (GET)**  
- Returns model evaluation metrics computed on the held-out test set.

---

### 2.6 API Documentation Module

**Tool:**  
Flasgger (Swagger)

**Endpoint:**  
/apidocs

**Purpose:**
- Interactive API documentation  
- Browser-based testing  
- CSV upload support without external tools  

---

## 3. Data Flow

1. User uploads raw CSV file via Swagger UI  
2. Flask API receives the request  
3. Feature engineering module processes the data  
4. Processed features are passed to the trained model  
5. Model generates volatility predictions  
6. API returns results in JSON format  

---

## 4. Error Handling

- Missing query parameters  
- Invalid or missing CSV file  
- Missing required columns  
- Insufficient data after preprocessing  
- Errors return meaningful HTTP 400 responses  

---

## 5. Design Considerations

- Prevents time-series data leakage  
- Maintains feature order consistency  
- Separates training and inference logic  
- Ensures modular and maintainable codebase  

---

## 6. Conclusion

The low-level design ensures a clear, modular, and reproducible implementation, enabling reliable model deployment and future scalability.
