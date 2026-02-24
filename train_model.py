import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/triage_dataset.csv")

# -------- Intent Model --------
vectorizer = TfidfVectorizer()
X_text = vectorizer.fit_transform(df["text"])
y_intent = df["intent"]

X_train, X_test, y_train, y_test = train_test_split(
    X_text, y_intent, test_size=0.2, random_state=42
)

intent_model = RandomForestClassifier()
intent_model.fit(X_train, y_train)

joblib.dump(intent_model, "models/intent_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

# -------- Risk Model --------
features = ["age", "sleep_hours", "social_interaction_score", "previous_history"]
X_risk = df[features]
y_risk = df["risk_score"]

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
    X_risk, y_risk, test_size=0.2, random_state=42
)

risk_model = RandomForestRegressor()
risk_model.fit(X_train_r, y_train_r)

joblib.dump(risk_model, "models/risk_model.pkl")

print("Models trained successfully.")