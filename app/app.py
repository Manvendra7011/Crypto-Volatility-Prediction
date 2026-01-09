from flask import Flask,request, jsonify
import joblib
import numpy as np
import pandas as pd
from flasgger import Swagger
from src.features import engineer_features

app = Flask(__name__)
Swagger(app)

# Load trained model
bundle = joblib.load("./models/crypto_volatility_model.pkl")
model = bundle["model"]
FEATURE_COLUMNS = bundle["features"]
model_metrics = bundle["metrics"]

@app.route("/", methods=["GET"])
def home():
    return """
    <h1>Crypto Volatility Prediction API</h1>
    <p>Status: Running ✅</p>

    <h3>Available Endpoints</h3>
    <ul>
        <li><b>GET</b> /health</li>
        <li><b>GET</b> /metrics</li>
        <li><b>POST</b> /predict?crypto_name=Bitcoin</li>
        <li><b>GET</b> /apidocs (Swagger UI)</li>
    </ul>

    <p>Use <code>/apidocs</code> to test the API interactively.</p>
    """

@app.route("/metrics",methods=["GET"])
def metrics():
    return jsonify({
        "model":"GradientBoostRegressor",
        "metrics":model_metrics
    })

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "OK",
        "message": "Crypto Volatility API is running"
    })

@app.route("/predict", methods=["POST"])
def predict():
    """
    Predict cryptocurrency volatility
    ---
    consumes:
      - multipart/form-data
    parameters:
      - name: crypto_name
        in: query
        type: string
        required: true
        description: Name of the cryptocurrency
        example: Bitcoin
      - name: file
        in: formData
        type: file
        required: true
        description: CSV file containing raw OHLC crypto data
    responses:
      200:
        description: Successful prediction
        examples:
          application/json:
            crypto_name: Bitcoin
            num_predictions: 3200
            latest_prediction: 0.0318
      400:
        description: Invalid input
    """
    crypto_name = request.args.get("crypto_name")

    if not crypto_name:
        return jsonify({"error": "crypto_name query parameter is required"}), 400

    if "file" not in request.files:
        return jsonify({"error": "CSV file not provided"}), 400

    file = request.files["file"]

    try:
        df = pd.read_csv(file)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    # Validate required raw columns
    required_raw_cols = [
        "crypto_name", "date", "open", "high", "low",
        "close", "volume", "marketCap"
    ]

    missing_cols = [c for c in required_raw_cols if c not in df.columns]
    if missing_cols:
        return jsonify({
            "error": "Missing required columns",
            "missing_columns": missing_cols
        }), 400

    # Feature engineering (SINGLE SOURCE OF TRUTH)
    df = engineer_features(df)

    # Filter selected crypto AFTER feature engineering
    df = df[df["crypto_name"] == crypto_name]

    if df.empty:
        return jsonify({
            "error": f"No sufficient data available for crypto: {crypto_name}"
        }), 400

    X = df[FEATURE_COLUMNS]

    predictions = model.predict(X)

    return jsonify({
        "crypto_name": crypto_name,
        "num_predictions": len(predictions),
        "latest_prediction": float(predictions[-1]),
        "predictions": predictions.tolist()
    })


if __name__ == "__main__":
    app.run(debug=True)
