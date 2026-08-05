"""
Trains the spam classifier and saves it to model.pkl
Run this once locally: python train_model.py
"""

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Load data
data = pd.read_csv("spam.csv", encoding="latin-1")
data = data.iloc[:, :2]
data.columns = ["Category", "Message"]

data["Spam"] = data["Category"].map({"ham": 0, "spam": 1})

X = data["Message"]
y = data["Spam"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# 2. Build + train pipeline
model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(X_train, y_train)
print("Training Completed")

# 3. Evaluate
prediction = model.predict(X_test)
accuracy = accuracy_score(y_test, prediction)
print("Accuracy :", accuracy * 100)
print(classification_report(y_test, prediction))
print(confusion_matrix(y_test, prediction))

# 4. Save model to disk so the web app can load it instantly
joblib.dump(model, "model.pkl")
print("Saved trained model to model.pkl")
