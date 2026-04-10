import streamlit as st
import pandas as pd
import sqlite3

st.title("Fraud Detection Dashboard")

conn = sqlite3.connect("database/fraud_detection.db")
df = pd.read_sql("SELECT * FROM transactions", conn)

st.write(df)

st.bar_chart(df['is_fraud'].value_counts())