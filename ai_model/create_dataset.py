
import pandas as pd
import random

random.seed(42)

data = []

for i in range(500):

    mood = random.randint(1, 5)
    sleep_hours = round(random.uniform(3, 10), 1)
    sleep_quality = random.randint(1, 5)
    stress_score = random.randint(0, 30)
    journal_sentiment = random.randint(-1, 1)
    facial_expression = random.randint(1, 5)
    heart_rate = random.randint(55, 120)

    distress_score = 0

    if mood <= 2:
        distress_score += 2

    if sleep_hours < 6:
        distress_score += 1

    if sleep_quality <= 2:
        distress_score += 1

    if stress_score >= 21:
        distress_score += 2
    elif stress_score >= 11:
        distress_score += 1

    if journal_sentiment == -1:
        distress_score += 2

    if facial_expression <= 2:
        distress_score += 1

    if heart_rate > 100:
        distress_score += 1

    if distress_score >= 5:
        distress_level = 2
    elif distress_score >= 3:
        distress_level = 1
    else:
        distress_level = 0

    data.append([
        mood,
        sleep_hours,
        sleep_quality,
        stress_score,
        journal_sentiment,
        facial_expression,
        heart_rate,
        distress_level
    ])

columns = [
    "mood",
    "sleep_hours",
    "sleep_quality",
    "stress_score",
    "journal_sentiment",
    "facial_expression",
    "heart_rate",
    "distress_level"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("ai_model/training_data.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
print("\nDistress level distribution:")
print(df["distress_level"].value_counts().sort_index())

