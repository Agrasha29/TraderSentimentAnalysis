import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load merged dataset
merged = pd.read_csv("data/merged_data.csv")

# Sentiment distribution
sns.countplot(x='classification', data=merged)
plt.title("Trades by Market Sentiment")
plt.show()

# Average PnL by sentiment
avg_pnl = merged.groupby('classification')['Closed PnL'].mean()
print("Average Closed PnL by sentiment:\n", avg_pnl)

# Leverage vs sentiment
sns.boxplot(x='classification', y='leverage', data=merged)
plt.title("Leverage vs Sentiment")
plt.show()

# Correlation heatmap
corr = merged[['sentiment_score','leverage','Size USD','Closed PnL']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.show()
