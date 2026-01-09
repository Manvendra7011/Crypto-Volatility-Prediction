# Final Report
## Cryptocurrency Volatility Prediction System

---

## 1. Problem Statement

Cryptocurrency markets are highly volatile, making risk management and informed decision-making challenging for traders and investors. Volatility refers to the degree of variation in the price of a cryptocurrency over time. Accurate volatility prediction can help market participants anticipate periods of instability and adjust their strategies accordingly.

The objective of this project is to build a machine learning system that predicts cryptocurrency volatility using historical market data such as OHLC prices, trading volume, and market capitalization.

---

## 2. Dataset Description

The dataset consists of historical daily market data for multiple cryptocurrencies. Each record represents a single trading day for a cryptocurrency.

**Key Features:**
- crypto_name
- date
- open
- high
- low
- close
- volume
- marketCap

The dataset contains data for more than 50 cryptocurrencies across multiple years.

---

## 3. Data Preprocessing

The following preprocessing steps were applied:

- Conversion of date column to datetime format
- Sorting data by cryptocurrency and date
- Removal of irrelevant columns
- Handling missing and infinite values
- Ensuring consistent data formatting

Preprocessing ensured data consistency and readiness for feature engineering.

---

## 4. Exploratory Data Analysis (EDA)

EDA was performed to understand price behavior and volatility patterns.

**Key observations:**
- Cryptocurrency prices show strong non-stationary behavior
- Volatility exhibits clustering, with periods of high and low variance
- Volume and volatility show positive correlation during high market activity
- High–Low price range is strongly associated with volatility

Visualizations included:
- Price trends over time
- Volatility trends
- Distribution of volatility
- Correlation heatmaps

---

## 5. Feature Engineering

To capture market dynamics, the following features were engineered:

- Daily Return
- Rolling Volatility (14-day window)
- Rolling Mean of Daily Return (7-day window)
- High–Low Price Range
- Lagged Volatility (previous day)

Feature engineering was implemented in a reusable Python module and used consistently during both training and inference to avoid training–serving skew.

---

## 6. Model Selection and Training

Multiple regression models were evaluated, including:

- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor
- AdaBoost Regressor

Gradient Boosting Regressor was selected due to its superior performance on time-series volatility data.

---

## 7. Hyperparameter Tuning

Hyperparameter tuning was performed using GridSearchCV with TimeSeriesSplit to respect the temporal nature of the data and avoid data leakage.

Key tuned parameters included:
- Number of estimators
- Learning rate
- Maximum depth
- Subsampling ratio

---

## 8. Model Evaluation

The final model was evaluated on a held-out test set using the following metrics:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

**Evaluation Results:**
- High R² score indicating strong explanatory power
- Low MAE and RMSE demonstrating accurate volatility predictions

These metrics confirm that the model generalizes well to unseen data.

---

## 9. Model Deployment

The trained model was deployed using a Flask-based REST API.

**Key features of deployment:**
- CSV file upload support
- Cryptocurrency selection via query parameter
- Real-time volatility prediction
- Swagger UI integration for interactive API testing
- Dedicated endpoint for model evaluation metrics

Model, feature order, and evaluation metrics were persisted using joblib to ensure reproducibility.

---

## 10. System Architecture Summary

The system follows a two-phase architecture:
- Offline training and model selection
- Online inference via REST API

Feature engineering logic is shared across both phases to ensure consistency.

---

## 11. Key Insights

- Volatility is strongly influenced by recent price movements and historical volatility
- Rolling statistical features significantly improve predictive performance
- Tree-based ensemble models are well-suited for volatility prediction tasks
- Time-series-aware validation is critical for reliable evaluation

---

## 12. Conclusion

This project successfully demonstrates an end-to-end cryptocurrency volatility prediction system, from data preprocessing and feature engineering to model deployment and API integration. The modular and production-oriented design ensures scalability, maintainability, and real-world applicability.

The system can be extended to support additional cryptocurrencies, alternative volatility measures, or real-time data sources in the future.

---

## 13. Future Enhancements

- Support for real-time data ingestion
- Extension to deep learning models such as LSTM
- Model retraining automation
- Visualization dashboard for volatility trends
- Cloud-based deployment
