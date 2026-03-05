import pandas as pd
import pandas_ta as ta

def generate_features(df):
    """
    Step 2: Feature Engineering.
    Calculates technical indicators while handling edge cases for new/short-lived coins.
    """
    # Defensive check: ensure the column is accessible
    if 'crypto_name' not in df.columns:
        df = df.reset_index()

    # 1. Rolling Volatility (Target)
    # Using a 7-day window as per project requirements
    df['returns'] = df.groupby('crypto_name')['close'].pct_change()
    df['rolling_volatility'] = df.groupby('crypto_name')['returns'].transform(lambda x: x.rolling(window=7).std())
    
    # 2. Liquidity Ratio (Volume / Market Cap)
    df['liquidity_ratio'] = df['volume'] / df['marketCap']
    
    # Initialize indicator columns with NaN to avoid assignment errors
    df['bb_upper'] = pd.NA
    df['bb_lower'] = pd.NA
    df['atr'] = pd.NA

    # 3. Technical Indicators: Bollinger Bands and ATR
    unique_coins = df['crypto_name'].unique()
    for coin in unique_coins:
        mask = df['crypto_name'] == coin
        coin_data = df.loc[mask]

        # Only calculate if we have enough data (min 20 days for Bollinger Bands)
        if len(coin_data) >= 20:
            # Bollinger Bands
            bb = ta.bbands(coin_data['close'], length=20)
            if bb is not None and not bb.empty:
                # Using integer-based indexing or exact column names from pandas_ta
                df.loc[mask, 'bb_upper'] = bb.iloc[:, 2] # Usually BBU_20_2.0
                df.loc[mask, 'bb_lower'] = bb.iloc[:, 0] # Usually BBL_20_2.0
            
            # ATR (Average True Range)
            df.loc[mask, 'atr'] = ta.atr(coin_data['high'], coin_data['low'], coin_data['close'], length=14)

    # Conclusion: Drop rows that couldn't produce indicators
    # This ensures the final dataset is ready for training without missing values
    return df.dropna()