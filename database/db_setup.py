import sqlite3

def run_etl(df):
    conn = sqlite3.connect("database/fraud_detection.db")
    df.to_sql("transactions", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()