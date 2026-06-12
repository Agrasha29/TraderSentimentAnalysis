# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import classification_report, confusion_matrix

# # Load merged dataset
# merged = pd.read_csv("data/merged_data.csv")

# # Inspect columns (optional, helps debugging)
# print("Columns in dataset:", merged.columns.tolist())

# # Features and target
# # Adjust this list to match your actual dataset columns
# # For now, we'll use sentiment_score and Size USD
# X = merged[['sentiment_score', 'Size USD']]
# y = (merged['Closed PnL'] > 0).astype(int)  # profitable or not

# # Train-test split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Model
# model = RandomForestClassifier(random_state=42)
# model.fit(X_train, y_train)

# # Evaluation
# y_pred = model.predict(X_test)
# print("Accuracy:", model.score(X_test, y_test))
# print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
# print("\nClassification Report:\n", classification_report(y_test, y_pred))

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# Load dataset
merged = pd.read_csv("data/merged_data.csv")

# Features (expanded)
X = merged[['sentiment_score', 'Size USD', 'Execution Price', 'Fee']]
y = (merged['Closed PnL'] > 0).astype(int)

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=200, max_depth=10, random_state=42
)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print("Accuracy:", model.score(X_test, y_test))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
