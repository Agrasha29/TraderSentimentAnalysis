```markdown
# 📊 Trader Sentiment Analysis: Fear & Greed vs Trading Performance

## 📌 Overview
This project explores the relationship between **Bitcoin market sentiment (Fear & Greed Index)** and **trader performance on Hyperliquid**.

The goal is to understand whether emotional market conditions influence:
- Profitability of trades
- Risk-taking behavior (leverage, position size)
- Trading activity patterns

We combine sentiment data with historical trading records to perform:
- Data preprocessing
- Feature engineering
- Exploratory Data Analysis (EDA)
- Predictive modeling

---

## 🎯 Objective
To determine whether **market sentiment has a measurable impact on trading outcomes**, and to extract actionable insights that can improve trading strategies.

Key questions:
- Do traders perform better in Fear or Greed markets?
- Does sentiment influence risk-taking behavior?
- Can sentiment help predict trade profitability?

---

## 📂 Project Structure

```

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
└── README.md

````

---

## ⚙️ Workflow / Pipeline

### 1. Data Preprocessing
- Parsed timestamps and standardized date formats
- Handled missing values and inconsistent records
- Converted sentiment into structured categories / numeric encoding

### 2. Data Merging
- Aligned datasets on **date**
- Combined sentiment with each trade record
- Produced unified dataset (`merged_data.csv`)

### 3. Exploratory Data Analysis (EDA)
We analyzed:
- Profitability across sentiment regimes
- Trading volume distribution
- Leverage usage patterns
- Symbol-wise behavior (BTC, ETH, etc.)
- Win-rate variations

### 4. Machine Learning Model
- Target: Trade profitability (Positive / Negative Closed PnL)
- Features:
  - Sentiment score / classification
  - Execution price
  - Trade size
  - Leverage
- Model: Random Forest Classifier
- Evaluation metrics:
  - Accuracy
  - Precision / Recall / F1-score
  - Confusion Matrix

---

## 📊 Key Findings (Insights)

### 📉 1. Sentiment affects profitability
Traders show different performance patterns in Fear vs Greed regimes.

### ⚖️ 2. Risk increases in Greed phases
Higher leverage usage is observed during Greed, indicating FOMO-driven trading behavior.

### 📈 3. Activity spikes in extreme sentiment
Trading volume increases during:
- Extreme Fear (panic selling)
- Extreme Greed (overconfidence buying)

### 🪙 4. Asset-wise differences exist
BTC shows more stable behavior, while altcoins show higher volatility across sentiment changes.

### 🧠 5. Predictive signal exists (moderate strength)
Sentiment contributes to prediction but is not the only strong factor influencing profitability.

---

## 📈 Results Summary
- Model Accuracy: ~60–65% (baseline Random Forest)
- Sentiment provides weak-to-moderate predictive power
- Strongest influencing factors:
  - Trade size
  - Leverage
  - Market sentiment combination

---

## ▶️ How to Run

```bash
# Step 1: Preprocess data
python src/preprocess.py

# Step 2: Merge datasets
python src/merge.py

# Step 3: Run EDA
python src/eda.py

# Step 4: Train model
python src/models.py
````

---

## 📌 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib / Seaborn
* Scikit-learn

---

## ⚠️ Limitations

* Moderate accuracy due to noisy financial data
* Sentiment is a daily aggregated signal (not real-time)
* No macroeconomic or order book data included

---

## 🚀 Future Improvements

* Add technical indicators (RSI, MACD, volatility)
* Use XGBoost / LightGBM models
* Time-series modeling for better prediction
* Add regime detection (bull/bear markets)

---

## 🧾 Conclusion

This project demonstrates how market sentiment influences trader behavior and trading performance.

While sentiment alone is not a strong predictor, it provides valuable insights into:

* Market psychology
* Risk appetite
* Trading behavior shifts across regimes

Overall, this serves as a foundational pipeline for behavioral trading analytics using sentiment data.

```

