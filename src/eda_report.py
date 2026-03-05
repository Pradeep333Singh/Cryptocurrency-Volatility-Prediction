"""
MODULE: EDA Report
PURPOSE: Generates visualizations to analyze market patterns and feature correlations.
PROJECT REQUIREMENT: Summary of dataset statistics and basic visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_eda_plots(df):
    """
    Creates visual insights for the EDA Report. 
    Handles data type conversion to prevent plotting errors.
    """
    # 1. DATA PREPARATION FOR PLOTTING
    # Ensure all numeric features are float type and dates are datetime
    numeric_cols = ['close', 'volume', 'marketCap', 'rolling_volatility', 
                    'liquidity_ratio', 'bb_upper', 'bb_lower', 'atr']
    
    # Convert technical indicators to float (fixing the TypeError)
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    df['date'] = pd.to_datetime(df['date'])
    
    # Set the aesthetic style
    sns.set_theme(style="whitegrid")
    
    # 2. FEATURE CORRELATION HEATMAP
    # Required Deliverable: 'Analyze data patterns, trends, and correlations'
    plt.figure(figsize=(12, 8))
    correlation_matrix = df[numeric_cols].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Feature Correlation Matrix: Volatility & Liquidity')
    plt.savefig('docs/correlation_heatmap.png')
    plt.close()

    # 3. BOLLINGER BAND TREND (BITCOIN EXAMPLE)
    # Demonstrates 'Bollinger Bands' as requested in the PDF
    btc_data = df[df['crypto_name'] == 'Bitcoin'].tail(100)
    
    plt.figure(figsize=(14, 7))
    plt.plot(btc_data['date'], btc_data['close'], label='Close Price', color='black', linewidth=1.5)
    
    # Plotting the bands
    plt.plot(btc_data['date'], btc_data['bb_upper'], label='Upper Bollinger Band', color='red', alpha=0.6, linestyle='--')
    plt.plot(btc_data['date'], btc_data['bb_lower'], label='Lower Bollinger Band', color='green', alpha=0.6, linestyle='--')
    
    # Filling the volatility zone (Fixed: ensured inputs are numeric floats)
    plt.fill_between(btc_data['date'], 
                     btc_data['bb_lower'].astype(float), 
                     btc_data['bb_upper'].astype(float), 
                     color='gray', alpha=0.2, label='Volatility Range')
    
    plt.title('Bitcoin Volatility Analysis: 100-Day Price & Bollinger Bands')
    plt.xlabel('Timeline')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.savefig('docs/btc_bollinger_bands.png')
    plt.close()

    print("--- EDA SUCCESS ---")
    print("Visualizations generated: correlation_heatmap.png and btc_bollinger_bands.png")