import pandas as pd

def create_features(df):
    df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
    df['is_night'] = df['hour'].apply(lambda x: 1 if x < 6 else 0)
    return df