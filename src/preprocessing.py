import pandas as pd

def clean_data(file_path):
    """
    Step 1: Data Collection & Cleaning.
    Forces 'crypto_name' to remain a column to satisfy the Feature Engineering module.
    """
    df = pd.read_csv(file_path)
    
    # Standardize date and sort for time-series consistency [cite: 27, 32]
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by=['crypto_name', 'date'])
    
    # Handle missing values per-group [cite: 27, 32]
    # We use a more explicit method to avoid index issues
    df = df.groupby('crypto_name', group_keys=True).apply(lambda x: x.ffill().bfill())
    
    # BRUTE FORCE: If crypto_name became the index, this brings it back as a column
    if 'crypto_name' not in df.columns:
        df = df.reset_index(level=0, drop=False)
    
    # Ensure there's no duplicate index from the reset
    df = df.reset_index(drop=True)
    
    # Final check before passing to feature engineering
    if 'crypto_name' not in df.columns:
        # Emergency backup if the above failed
        df.rename(columns={df.index.name: 'crypto_name'}, inplace=True)
        df = df.reset_index(drop=True)

    print(f"Verified Columns for Pipeline: {df.columns.tolist()}")
    return df