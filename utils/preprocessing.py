import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(df):
    # Fill missing values
    df = df.ffill()

    # Normalize
    scaler = StandardScaler()
    df[['amount']] = scaler.fit_transform(df[['amount']])

    return df