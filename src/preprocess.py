import pandas as pd

# Load datasets
sentiment = pd.read_csv("data/fear_greed_index.csv")
trades = pd.read_csv("data/historical_data.csv")

# Convert timestamps
sentiment['date'] = pd.to_datetime(sentiment['date'])

# 👇 Fix: use dayfirst=True for trades
trades['Timestamp IST'] = pd.to_datetime(trades['Timestamp IST'], dayfirst=True)

# Encode sentiment
sentiment['sentiment_score'] = sentiment['classification'].map({
    'Extreme Fear': 0,
    'Fear': 1,
    'Neutral': 2,
    'Greed': 3,
    'Extreme Greed': 4
})

# Save cleaned versions
sentiment.to_csv("data/sentiment_clean.csv", index=False)
trades.to_csv("data/trades_clean.csv", index=False)


