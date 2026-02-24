# 🧠 AI-Powered Mental Health Triage System
### Prototype for Public Healthcare & Tele-Helpline Infrastructure

An AI-driven triage engine designed for public mental health systems such as TELEMANAS, state helplines, hospitals, and NGOs.

This system automatically:

- Classifies mental health intent (NLP model)
- Predicts distress risk score (ML regression model)
- Assigns triage level (LOW / MEDIUM / HIGH)
- Logs cases into a database
- Provides real-time analytics dashboard
- Secures API access via authentication

This prototype demonstrates how AI can support large-scale public mental health infrastructure.

---

## 🚀 Core Features

### 1️⃣ NLP Intent Classification
- English
- TF-IDF + RandomForest
- Detects:
  - Anxiety
  - Depression
  - Stress
  - Suicidal Intent

### 2️⃣ Risk Prediction Model
- Predicts severity score (0–1)
- Uses structured features:
  - Age
  - Sleep Hours
  - Social Interaction Score
  - Previous Mental Health History

### 3️⃣ Automated Triage Engine

| Risk Score | Level | Action |
|------------|--------|--------|
| < 0.40 | LOW | Self-help guidance |
| 0.40 – 0.75 | MEDIUM | Assign to counselor |
| > 0.75 | HIGH | Immediate escalation |

### 4️⃣ FastAPI Backend
- Production-ready REST API
- Swagger documentation
- Secure API key authentication
- Case logging to database

### 5️⃣ Case Database
- SQLite + SQLAlchemy ORM
- Persistent case storage
- Structured risk tracking

### 6️⃣ Admin Analytics Dashboard (Streamlit)
- Total cases
- High-risk case count
- Triage distribution
- Intent distribution
- Recent cases monitoring

---

## 🏗 System Architecture

User Input  
↓  
Intent Classification Model  
↓  
Risk Prediction Model  
↓  
Triage Decision Engine  
↓  
Database Logging  
↓  
Admin Dashboard Analytics  


# AI-Mental-Health-Triage
