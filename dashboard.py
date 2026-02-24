import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

st.title("Mental Health Triage Dashboard")

engine = create_engine("sqlite:///triage.db")
df = pd.read_sql("SELECT * FROM cases", engine)

if df.empty:
    st.warning("No data available yet.")
else:
    st.metric("Total Cases", len(df))
    st.metric("High Risk Cases", len(df[df["triage_level"] == "HIGH"]))

    st.subheader("Triage Distribution")
    st.bar_chart(df["triage_level"].value_counts())

    st.subheader("Intent Distribution")
    st.bar_chart(df["intent"].value_counts())

    st.subheader("Recent Cases")
    st.dataframe(df.tail(10))