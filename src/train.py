"""
MODULE: Model Training
PURPOSE: Trains a regressor with robust data handling for infinity/outliers.
PROJECT REQUIREMENT: Assess performance using RMSE, MAE, and R² score.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib

def train_volatility_model(data_path):
    df = pd.read_csv(data_path)
    
    features = ['close', 'volume', 'marketCap', 'liquidity_ratio', 'bb_upper', 'bb_lower', 'atr']
    target = 'rolling_volatility'
    
    # 1. ROBUST CLEANING: Replace Infinity and drop extreme outliers
    # Replace inf and -inf with NaN, then drop them
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.dropna(subset=features + [target])
    
    # 2. CAPPING: Large values can crash the float32 conversion in sklearn
    # We clip values at the 99th percentile to prevent "Value too large" errors
    for col in features:
        upper_limit = df[col].quantile(0.99)
        df[col] = df[col].clip(upper=upper_limit)

    X = df[features]
    y = df[target]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and train
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Predictions & Metrics
    predictions = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    # Save model
    import os
    if not os.path.exists('models'): os.makedirs('models')
    joblib.dump(model, 'models/volatility_model.pkl')
    
    return rmse, mae, r2