def triage_decision(risk_score):
    if risk_score > 0.75:
        return "HIGH"
    elif risk_score > 0.4:
        return "MEDIUM"
    else:
        return "LOW"