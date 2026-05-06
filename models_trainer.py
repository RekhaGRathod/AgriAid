import pandas as pd
import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Paths
DATASET_PATH = 'static/datasets/'
MODELS_PATH = 'static/models/'
if not os.path.exists(MODELS_PATH):
    os.makedirs(MODELS_PATH)

def train_crop_recommendation():
    print("Training Crop Recommendation Model...")
    df = pd.read_csv(os.path.join(DATASET_PATH, 'crop_recommendation.csv'))
    X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    with open(os.path.join(MODELS_PATH, 'crop_recommendation.pkl'), 'wb') as f:
        pickle.dump(model, f)
    print("Crop Recommendation Model Saved.")

def train_fertilizer_recommendation():
    print("Training Fertilizer Recommendation Model...")
    df = pd.read_csv(os.path.join(DATASET_PATH, 'fertilizer_prediction.csv'))
    
    # Preprocessing: Clean column names (strip spaces, handle misspellings)
    df.columns = [c.strip() for c in df.columns]
    if 'Temparature' in df.columns:
        df.rename(columns={'Temparature': 'Temperature'}, inplace=True)
    
    le_soil = LabelEncoder()
    le_crop = LabelEncoder()
    df['Soil Type'] = le_soil.fit_transform(df['Soil Type'])
    df['Crop Type'] = le_crop.fit_transform(df['Crop Type'])
    
    X = df[['Nitrogen', 'Potassium', 'Phosphorous', 'Temperature', 'Humidity', 'Moisture', 'Soil Type', 'Crop Type']]
    y = df['Fertilizer Name']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Save model and encoders
    with open(os.path.join(MODELS_PATH, 'fertilizer_recommendation.pkl'), 'wb') as f:
        pickle.dump({'model': model, 'le_soil': le_soil, 'le_crop': le_crop}, f)
    print("Fertilizer Recommendation Model Saved.")

def train_price_predictor():
    print("Training Price Prediction Models...")
    # For price prediction, we often have year/month/rainfall -> WPI
    # The 23 CSVs have: Month, Year, Rainfall, WPI
    crops = [f.split('.')[0] for f in os.listdir(DATASET_PATH) if f.endswith('.csv') and f not in ['crop_recommendation.csv', 'fertilizer_prediction.csv']]
    
    price_models = {}
    for crop in crops:
        try:
            df = pd.read_csv(os.path.join(DATASET_PATH, f"{crop}.csv"))
            # Standardize columns
            df.columns = [c.strip() for c in df.columns]
            # Features: Month_Num, Rainfall, WPI (of last month maybe? or just linear)
            # The base project uses: Index, Rainfall, WPI
            # We'll use Index (time) and Rainfall to predict WPI
            X = df[['Rainfall']] # Simplified, usually time is needed
            X['Time'] = df.index
            y = df['WPI']
            
            model = RandomForestRegressor(n_estimators=50, random_state=42)
            model.fit(X, y)
            price_models[crop] = model
        except Exception as e:
            print(f"Error training {crop}: {e}")
            
    with open(os.path.join(MODELS_PATH, 'price_prediction.pkl'), 'wb') as f:
        pickle.dump(price_models, f)
    print("Price Prediction Models Saved.")

if __name__ == '__main__':
    # We need to wait for datasets to be downloaded first
    if os.path.exists(os.path.join(DATASET_PATH, 'crop_recommendation.csv')):
        train_crop_recommendation()
        train_fertilizer_recommendation()
        train_price_predictor()
    else:
        print("Datasets not found. Run download_datasets.py first.")
