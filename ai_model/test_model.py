
import joblib
import pandas as pd


model = joblib.load("ai_model/distress_model.pkl")


test_data = pd.DataFrame([
    {
        "mood": 5,
        "sleep_hours": 8,
        "sleep_quality": 5,
        "stress_score": 5,
        "journal_sentiment": 1,
        "facial_expression": 5,
        "heart_rate": 65
    },
    {
        "mood": 3,
        "sleep_hours": 6,
        "sleep_quality": 3,
        "stress_score": 15,
        "journal_sentiment": 0,
        "facial_expression": 3,
        "heart_rate": 85
    },
    {
        "mood": 1,
        "sleep_hours": 4,
        "sleep_quality": 1,
        "stress_score": 28,
        "journal_sentiment": -1,
        "facial_expression": 1,
        "heart_rate": 110
    }
])


predictions = model.predict(test_data)


for i in range(len(predictions)):

    if predictions[i] == 0:
        level = "Low"

    elif predictions[i] == 1:
        level = "Moderate"

    else:
        level = "High"

    print("Test", i + 1, ":", level)

