import pandas as pd

# Load cleaned data
sentiment = pd.read_csv("data/sentiment_clean.csv")
trades = pd.read_csv("data/trades_clean.csv")

# Convert to date
trades['date'] = pd.to_datetime(trades['Timestamp IST'], errors='coerce').dt.date
sentiment['date'] = pd.to_datetime(sentiment['date'], errors='coerce').dt.date

# Merge
merged = trades.merge(
    sentiment[['date', 'classification', 'sentiment_score']],
    on='date',
    how='left'
)

# Save merged dataset
merged.to_csv("data/merged_data.csv", index=False)
print("Merged dataset saved with shape:", merged.shape)
