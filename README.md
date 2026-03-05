# Cryptocurrency Volatility Prediction Pipeline

## 📌 Project Overview
This project is a professional machine learning pipeline designed to forecast volatility in the cryptocurrency market. By analyzing historical daily OHLC (Open, High, Low, Close) prices, volume, and market capitalization, the system engineers predictive signals to help manage financial risk and optimize portfolio allocation.

## 🛠️ System Architecture
The project follows a modular **Pipeline Architecture**:
1. **Data Preprocessing**: Cleaning and time-series alignment.
2. **Feature Engineering**: Calculation of Bollinger Bands, ATR, and Liquidity Ratios.
3. **EDA Report**: Automated generation of correlation heatmaps and trend diagrams.
4. **Documentation**: Comprehensive HLD, LLD, and Final Reports.

## 📊 Key Features Engineered
Based on the project requirements, the following features were developed:
* **Rolling Volatility**: 7-day standard deviation of returns (Target Variable).
* **Liquidity Ratio**: Volume divided by Market Cap to measure market depth.
* **Bollinger Bands**: Identifying price boundaries and volatility "squeezes."
* **ATR (Average True Range)**: Measuring the intensity of daily price movements.

## 🚀 How to Run
1. **Clone the repository**:
   ```bash
   git clone <your-repo-link>
   cd "Cryptocurrency Project"