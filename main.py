from fastapi import FastAPI, Depends
from pydantic import BaseModel
import joblib

from database import SessionLocal, Case
from triage_engine import triage_decision
from auth import verify_api_key

app = FastAPI(title="AI Mental Health Triage System")

intent_model = joblib.load("models/intent_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")
risk_model = joblib.load("models/risk_model.pkl")

class UserInput(BaseModel):
    text: str
    age: int
    sleep_hours: int
    social_interaction_score: int
    previous_history: int

@app.post("/triage")
def triage(user: UserInput, api_key: str = Depends(verify_api_key)):

    # Predict intent
    X_text = vectorizer.transform([user.text])
    intent = intent_model.predict(X_text)[0]

    # Predict risk
    features = [[
        user.age,
        user.sleep_hours,
        user.social_interaction_score,
        user.previous_history
    ]]
    risk_score = float(risk_model.predict(features)[0])

    level = triage_decision(risk_score)

    # Save case
    db = SessionLocal()
    new_case = Case(
        text=user.text,
        intent=intent,
        risk_score=risk_score,
        triage_level=level
    )
    db.add(new_case)
    db.commit()
    db.close()

    return {
        "intent": intent,
        "risk_score": round(risk_score, 2),
        "triage_level": level
    }