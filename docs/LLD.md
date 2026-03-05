# Low-Level Design (LLD): Component Implementation Details

## 1. Overview
[cite_start]This document provides a detailed breakdown of the internal logic and functions within the Cryptocurrency Volatility Prediction pipeline. [cite_start]It describes the specific transformations, mathematical formulas, and data-handling techniques used to fulfill the project requirements.

## 2. Preprocessing Module (`src/preprocessing.py`)
[cite_start]This component is responsible for data cleaning and ensuring a consistent state for time-series analysis[cite: 32].

### Function: `clean_data(file_path)`
* [cite_start]**Logic**: Loads the raw CSV and standardizes the `date` column using `pd.to_datetime`[cite: 32].
* [cite_start]**Handling Missing Values**: Uses a grouped `ffill()` (Forward Fill) and `bfill()` (Backward Fill) approach per `crypto_name` to maintain price continuity without leaking data between assets[cite: 27, 32].
* [cite_start]**Sorting**: Explicitly sorts data by `crypto_name` and `date` to ensure valid rolling window calculations[cite: 31].
* **Integrity Check**: Utilizes `reset_index()` to ensure the grouping key remains a standard column for downstream modules.

## 3. Feature Engineering Module (`src/feature_engineering.py`)
[cite_start]This module implements the core financial indicators and liquidity trends requested in the problem statement[cite: 29, 34].

### Function: `generate_features(df)`
* [cite_start]**Rolling Volatility**: Calculates the percentage change in 'Close' prices and derives a 7-day rolling standard deviation to serve as the target variable[cite: 34].
* [cite_start]**Liquidity Ratio**: Implements a custom feature calculated as `Volume / MarketCap` to assess market depth[cite: 34].
* [cite_start]**Bollinger Bands**: Utilizes `pandas_ta` to calculate the Upper and Lower bands (20-period SMA with 2 standard deviations) to identify price boundaries[cite: 34].
* [cite_start]**Average True Range (ATR)**: A 14-period ATR is calculated to measure the intensity of daily price movements, accounting for market gaps[cite: 34].
* **Edge Case Handling**: Implements a length check (`len(data) >= 20`) to prevent calculation errors on newly listed assets with insufficient history.

## 4. EDA & Visualization Module (`src/eda_report.py`)
[cite_start]Responsible for generating the statistical summaries and diagrams required for the final report[cite: 53, 63].

### Function: `generate_eda_plots(df)`
* [cite_start]**Heatmap**: Generates a correlation matrix using Seaborn to visualize the relationship between liquidity features and the target volatility[cite: 55].
* [cite_start]**Time-Series Analysis**: Overlays calculated Bollinger Bands onto price trends to visually validate the "Volatility Range"[cite: 63].
* **Type Conversion**: Explicitly casts engineered features to `float` to ensure compatibility with Matplotlib plotting engines.

## 5. Main Orchestrator (`main.py`)
* [cite_start]**Pipeline Flow**: Acts as the system controller, sequencing the data flow from `Preprocessing` -> `Feature Engineering` -> `EDA`[cite: 59].
* [cite_start]**I/O Management**: Handles the reading of the input dataset and the saving of the final "Cleaned and Prepared" CSV[cite: 66, 67].