# 📊 Trader Sentiment Analysis

### Fear & Greed vs Hyperliquid Trading Performance

---

## 🚀 Overview

Trader Sentiment Analysis is a behavioral analytics project designed to explore how **Bitcoin market sentiment** influences **trading performance on Hyperliquid**.

By combining the **Fear & Greed Index** with historical trade data, this project uncovers patterns in trader profitability, risk-taking behavior, and market participation across different emotional market regimes.

It goes beyond simple profit analysis by providing:

* 📈 Sentiment-driven trading insights
* 💰 Profitability analysis across market conditions
* ⚖️ Risk behavior evaluation using leverage
* 🤖 Machine Learning-based profitability prediction
* 📊 Visual analytics for decision-making

---

## 🎯 Objectives

This project aims to answer the following questions:

* Do traders perform better during Fear or Greed periods?
* Does market sentiment influence leverage usage?
* How does trading activity vary across sentiment regimes?
* Can sentiment help predict whether a trade will be profitable?

---

## 📂 Project Structure

```text
TraderSentimentAnalysis/
│
├── data/
│   ├── fear_greed_index.csv
│   ├── historical_data.csv
│   ├── sentiment_clean.csv
│   ├── trades_clean.csv
│   └── merged_data.csv
│
├── src/
│   ├── preprocess.py
│   ├── merge.py
│   ├── eda.py
│   └── models.py
│
├── notebooks/
│
└── README.md
```

---

## ⚙️ Workflow

### 🧹 1. Data Preprocessing

* Cleaned sentiment and trading datasets
* Standardized timestamp formats
* Handled missing values
* Encoded sentiment labels into numerical representations

---

### 🔗 2. Data Integration

* Converted trade timestamps into daily records
* Merged Fear & Greed data with Hyperliquid trades
* Created a unified dataset for downstream analysis

---

### 📊 3. Exploratory Data Analysis

The analysis focuses on:

* Average Closed PnL by sentiment
* Win-rate comparison across sentiment regimes
* Trading volume trends
* Leverage distribution analysis
* Symbol-wise performance patterns

---

### 🤖 4. Machine Learning Modeling

#### Features

* Sentiment Classification
* Sentiment Score
* Execution Price
* Trade Size
* Leverage

#### Target

* Trade Profitability (Positive vs Negative Closed PnL)

#### Model

* Random Forest Classifier

#### Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

---

## 📈 Key Insights

### 📉 1. Market Sentiment Influences Performance

Trading outcomes vary significantly between Fear and Greed periods, suggesting that market psychology impacts profitability.

---

### ⚖️ 2. Greed Encourages Higher Risk

Leverage usage tends to increase during Greed phases, indicating stronger risk appetite and FOMO-driven behavior.

---

### 📊 3. Extreme Emotions Drive Activity

Periods of Extreme Fear and Extreme Greed exhibit elevated trading participation compared to neutral conditions.

---

### 🪙 4. Asset-Specific Differences Exist

BTC shows relatively stable behavior, while alternative assets demonstrate greater sensitivity to sentiment shifts.

---

### 🧠 5. Sentiment Offers Predictive Value

Although sentiment alone is insufficient for accurate forecasting, it contributes meaningful information when combined with trading features.

---

## 📋 Results

| Metric         | Result                            |
| -------------- | --------------------------------- |
| Model          | Random Forest                     |
| Accuracy       | ~60–65%                           |
| Target         | Trade Profitability               |
| Primary Signal | Trade Size + Leverage + Sentiment |

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Jupyter Notebook

---

## ▶️ How to Run

```bash
# Preprocess datasets
python src/preprocess.py

# Merge sentiment and trading data
python src/merge.py

# Perform exploratory analysis
python src/eda.py

# Train and evaluate the model
python src/models.py
```

---

## ⚠️ Limitations

* Financial markets are inherently noisy and influenced by multiple external factors.
* The Fear & Greed Index is a daily aggregated signal rather than a real-time sentiment measure.
* Macroeconomic events, news sentiment, and order book dynamics are not incorporated.
* The predictive model provides baseline performance and should not be interpreted as trading advice.

---

## 🚀 Future Enhancements

* Incorporate technical indicators such as RSI, MACD, and ATR.
* Experiment with advanced models like XGBoost and LightGBM.
* Apply time-series forecasting techniques.
* Introduce market regime detection (bull vs bear markets).
* Build an interactive dashboard for real-time visualization.

---

## 📝 Conclusion

Trader Sentiment Analysis demonstrates how market psychology influences trading behavior and profitability.

While sentiment is not a standalone predictor of success, it provides valuable context regarding trader decision-making, risk appetite, and market dynamics.

This project showcases an end-to-end data science workflow:

**Data Collection → Preprocessing → EDA → Modeling → Evaluation → Insights**

---

## 👨‍💻 Author

**Agrasha Patel**
B.Tech CSE (AIML) Student
Passionate about AI, Machine Learning, and Data-Driven Problem Solving.
