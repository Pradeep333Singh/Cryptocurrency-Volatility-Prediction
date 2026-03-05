"""
PROJECT: Cryptocurrency Volatility Prediction
MODULE: Main Pipeline (Orchestrator)
PURPOSE: Integrates Preprocessing and Feature Engineering into a single execution flow.
AUTHOR: Dr. Pradeep Singh
"""

import os
from src.preprocessing import clean_data
from src.feature_engineering import generate_features
from src.eda_report import generate_eda_plots
from src.train import train_volatility_model

def run_pipeline():
    # 1. PATH CONFIGURATION
    # We define the path to our raw data as per the project structure [cite: 31]
    input_path = 'data/crypto_dataset.csv'
    output_path = 'data/processed_crypto_data.csv'

    print("--- Starting Project Pipeline ---")

    # 2. DATA PREPROCESSING STEP
    # Here we handle missing values and ensure data consistency [cite: 27, 32]
    # This fulfills the 'Data Collection' and 'Preprocessing' requirements of the PDF [cite: 31, 32]
    print("\n[1/3] Preprocessing Data...")
    if not os.path.exists(input_path):
        print(f"Error: Could not find {input_path}. Please ensure the dataset is in the 'data' folder.")
        return

    df_cleaned = clean_data(input_path)

    # 3. FEATURE ENGINEERING STEP
    # We transform raw prices into technical indicators like Bollinger Bands and ATR [cite: 34]
    # We also calculate the Liquidity Ratio as specifically requested [cite: 34]
    print("\n[2/3] Engineering Features (Bollinger Bands, ATR, Liquidity Ratio)...")
    df_featured = generate_features(df_cleaned)

    # 4. DATA SAVING (FOR MODEL TRAINING)
    # We save the 'Cleaned and Prepared' dataset as required for the final submission [cite: 51, 66]
    print(f"\n[3/3] Saving processed data to {output_path}...")
    df_featured.to_csv(output_path, index=False)

    print("\n[4/4] Generating EDA Report Visualizations...")
    generate_eda_plots(df_featured)

    # 5. MODEL TRAINING & EVALUATION
    print("\n[5/5] Training Model and Calculating Accuracy Scores...")
    if not os.path.exists('models'): os.makedirs('models')
    rmse, mae, r2 = train_volatility_model(output_path)
    
    

    print("\n--- Pipeline Completed Successfully ---")
    print(f"\nFinal Performance Metrics:")
    print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
    print(f"R-Squared (Accuracy) Score: {r2:.4f}")
    
if __name__ == "__main__":
    run_pipeline()