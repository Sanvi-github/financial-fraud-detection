# 💳 Financial Fraud Detection System

## Overview
This project detects fraudulent financial transactions using Machine Learning and provides real-time monitoring via dashboard.

## Features
- ETL pipeline with SQLite
- ML Models (Random Forest, Logistic Regression)
- Real-time detection (Kafka, Spark)
- Email alert system
- Interactive dashboard (Streamlit)

## Run Project

### Install dependencies
pip install -r requirements.txt

### Run pipeline
python main.py

### Start dashboard
streamlit run dashboard/app.py