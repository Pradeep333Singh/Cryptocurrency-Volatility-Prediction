import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Set Page Config
st.set_page_config(page_title="Crypto Volatility Predictor", layout="wide")

# 1. LOAD DATA & MODEL
@st.cache_data
def load_data():
    df = pd.read_csv('data/processed_crypto_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()
model = joblib.load('models/volatility_model.pkl')

# 2. SIDEBAR - Navigation & Selection
st.sidebar.title("📊 Control Panel")
selected_coin = st.sidebar.selectbox("Select Cryptocurrency", df['crypto_name'].unique())
coin_data = df[df['crypto_name'] == selected_coin].tail(100)

# 3. HEADER
st.title("🚀 Cryptocurrency Volatility Analytics")
st.markdown(f"**Current View:** Analyzing volatility trends for **{selected_coin}**")

# 4. KEY METRICS
col1, col2, col3 = st.columns(3)
latest_vol = coin_data['rolling_volatility'].iloc[-1]
latest_price = coin_data['close'].iloc[-1]
latest_liq = coin_data['liquidity_ratio'].iloc[-1]

col1.metric("Current Volatility", f"{latest_vol:.4f}")
col2.metric("Latest Price", f"${latest_price:,.2f}")
col3.metric("Liquidity Ratio", f"{latest_liq:.6f}")

# 5. INTERACTIVE CHART - Bollinger Bands
st.subheader(f"{selected_coin} Volatility Range (Bollinger Bands)")
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(coin_data['date'], coin_data['close'], label='Price', color='black')
ax.plot(coin_data['date'], coin_data['bb_upper'], '--', color='red', alpha=0.5, label='Upper Band')
ax.plot(coin_data['date'], coin_data['bb_lower'], '--', color='green', alpha=0.5, label='Lower Band')
ax.fill_between(coin_data['date'], coin_data['bb_lower'], coin_data['bb_upper'], color='gray', alpha=0.1)
ax.legend()
st.pyplot(fig)

# 6. MODEL PREDICTION
st.divider()
st.subheader("🤖 Machine Learning Forecast")
# Use the last row of data for prediction
features = ['close', 'volume', 'marketCap', 'liquidity_ratio', 'bb_upper', 'bb_lower', 'atr']
input_data = coin_data[features].tail(1)
prediction = model.predict(input_data)[0]

st.info(f"The Model predicts the next 7-day volatility for **{selected_coin}** will be: **{prediction:.4f}**")