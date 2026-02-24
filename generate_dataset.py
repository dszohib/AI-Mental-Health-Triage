import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

intents = {
    "anxiety": [
        "I feel nervous all the time",
        "Mujhe anxiety ho rahi hai",
        "My heart beats fast without reason",
        "I feel panic in crowded places"
    ],
    "depression": [
        "I feel hopeless",
        "Mera jeene ka mann nahi karta",
        "I feel empty inside",
        "Nothing makes me happy anymore"
    ],
    "stress": [
        "Work pressure is too much",
        "Exam stress is killing me",
        "I cannot handle responsibilities",
        "Too much tension at home"
    ],
    "suicidal": [
        "I want to end my life",
        "Jeene ka koi matlab nahi",
        "I feel like dying",
        "I don't want to live anymore"
    ]
}

data = []

for intent, texts in intents.items():
    for _ in range(250):
        text = random.choice(texts)
        age = random.randint(15, 60)
        sleep = random.randint(2, 8)
        social = random.randint(0, 10)
        previous_history = random.choice([0, 1])

        if intent == "suicidal":
            risk = random.uniform(0.8, 1.0)
        elif intent == "depression":
            risk = random.uniform(0.6, 0.85)
        elif intent == "anxiety":
            risk = random.uniform(0.4, 0.7)
        else:
            risk = random.uniform(0.2, 0.5)

        data.append([text, intent, age, sleep, social, previous_history, risk])

df = pd.DataFrame(data, columns=[
    "text", "intent", "age", "sleep_hours",
    "social_interaction_score", "previous_history", "risk_score"
])

df.to_csv("data/triage_dataset.csv", index=False)
print("Dataset generated successfully.")