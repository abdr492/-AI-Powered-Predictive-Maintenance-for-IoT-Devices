from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import pandas as pd
import traceback

app = Flask(__name__)

# Load trained model
try:
    model = joblib.load("predictive_maintenance_model.pkl")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST', 'OPTIONS'])
def predict():
    if request.method == 'OPTIONS':
        return jsonify({}), 200
        
    try:
        if model is None:
            return jsonify({"Error": "Model not loaded. Train the model first."}), 500
            
        data = request.get_json()
        if not data or not all(k in data for k in ("temperature", "vibration", "current")):
            return jsonify({"Error": "Missing sensor data"}), 400
            
        # Use pandas dataframe to suppress scikit-learn warnings about lacking feature names
        features = pd.DataFrame([data])
        prediction = model.predict(features)
        
        result = "Machine failure predicted!" if prediction[0] == 1 else "Machine is running normally."
        return jsonify({"Prediction": result})
    except Exception as e:
        print(f"Prediction Error: {e}")
        traceback.print_exc()
        return jsonify({"Error": "Internal Server Error"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)
