
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

import joblib


df = pd.read_csv("ai_model/training_data.csv")


X = df[
    [
        "mood",
        "sleep_hours",
        "sleep_quality",
        "stress_score",
        "journal_sentiment",
        "facial_expression",
        "heart_rate"
    ]
]

y = df["distress_level"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


model.fit(X_train, y_train)


y_pred = model.predict(X_test)


accuracy = accuracy_score(y_test, y_pred)


print("Model trained successfully!")
print("Accuracy:", accuracy)


joblib.dump(
    model,
    "ai_model/distress_model.pkl"
)


print("Model saved successfully!")

