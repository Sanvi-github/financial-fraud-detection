import pandas as pd
from utils.preprocessing import preprocess_data
from utils.feature_engineering import create_features
from database.db_setup import run_etl
from models.train_model import train_model

print("Loading data...")

df = pd.read_csv("data/raw/transactions.csv")

print("Preprocessing...")
df = preprocess_data(df)

print("Creating features...")
df = create_features(df)

print("Running ETL...")
run_etl(df)

print("Training model...")
train_model(df)

print("✅ DONE SUCCESSFULLY")