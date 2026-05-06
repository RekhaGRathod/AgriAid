from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Paths for models and datasets
DATASET_PATH = 'static/datasets/'
MODELS_PATH = 'static/models/'

# Ensure models directory exists
if not os.path.exists(MODELS_PATH):
    os.makedirs(MODELS_PATH)

# Helper function to load models safely
def load_model(name):
    path = os.path.join(MODELS_PATH, f"{name}.pkl")
    if os.path.exists(path):
        with open(path, 'rb') as f:
            return pickle.load(f)
    return None

import google.generativeai as genai

# Configure Gemini
GENAI_API_KEY = os.getenv("GEMINI_API_KEY")
if GENAI_API_KEY:
    genai.configure(api_key=GENAI_API_KEY)
    chatbot_model = genai.GenerativeModel('gemini-pro')
else:
    chatbot_model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/crop_recommendation', methods=['POST'])
def crop_recommendation():
    model = load_model('crop_recommendation')
    if not model:
        return jsonify({"status": "error", "message": "Model not trained"})
    
    data = request.get_json()
    features = [
        float(data.get('N', 0)),
        float(data.get('P', 0)),
        float(data.get('K', 0)),
        float(data.get('temperature', 25)),
        float(data.get('humidity', 70)),
        float(data.get('ph', 6.5)),
        float(data.get('rainfall', 100))
    ]
    prediction = model.predict([features])[0]
    return jsonify({"status": "success", "recommendation": prediction})

@app.route('/fertilizer_recommendation', methods=['POST'])
def fertilizer_recommendation():
    data_pack = load_model('fertilizer_recommendation')
    if not data_pack:
        return jsonify({"status": "error", "message": "Model not trained"})
    
    model = data_pack['model']
    le_soil = data_pack['le_soil']
    le_crop = data_pack['le_crop']
    
    data = request.get_json()
    # Simplified mapping for soil/crop type
    try:
        soil_type = le_soil.transform([data.get('soil_type', 'Clayey')])[0]
        crop_type = le_crop.transform([data.get('crop_type', 'Rice')])[0]
    except:
        soil_type = 0
        crop_type = 0

    features = [
        float(data.get('Nitrogen', 0)),
        float(data.get('Potassium', 0)),
        float(data.get('Phosphorous', 0)),
        float(data.get('Temperature', 25)),
        float(data.get('Humidity', 70)),
        float(data.get('Moisture', 50)),
        soil_type,
        crop_type
    ]
    prediction = model.predict([features])[0]
    return jsonify({"status": "success", "recommendation": prediction})

@app.route('/price_prediction', methods=['POST'])
def price_prediction():
    models = load_model('price_prediction')
    if not models:
        return jsonify({"status": "error", "message": "Models not trained"})
    
    data = request.get_json()
    crop = data.get('crop_name', 'Wheat')
    model = models.get(crop)
    
    if not model:
        return jsonify({"status": "error", "message": "Crop model not found"})
    
    # Generate simple time-based prediction
    # Assuming standard rainfall/time features
    predictions = []
    for i in range(5):
        # features: Rainfall, Time
        p = model.predict([[100, i + 100]])[0] # Mock features
        predictions.append(float(p))
        
    return jsonify({"status": "success", "prediction": predictions})

@app.route('/chatbot', methods=['POST'])
def chatbot():
    if not chatbot_model:
        return jsonify({"status": "error", "response": "Chatbot is currently offline. Please set the GEMINI_API_KEY environment variable to enable Krushi Talk."})
    
    data = request.get_json()
    user_query = data.get('query')
    
    try:
        response = chatbot_model.generate_content(f"You are Krushi Talk, an agricultural expert. Answer the following farmer query in a helpful and concise manner: {user_query}")
        return jsonify({"status": "success", "response": response.text})
    except Exception as e:
        return jsonify({"status": "error", "response": "I'm having trouble connecting to my AI brain. Please check your internet or API key."})

if __name__ == '__main__':
    app.run(debug=True)
