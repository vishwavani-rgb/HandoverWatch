import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

df = pd.read_csv("data/raw/deliveries.csv")

with conn.cursor() as cur:
    cur.execute("""
        CREATE TABLE IF NOT EXISTS deliveries (
            delivery_id TEXT PRIMARY KEY,
            customer_id TEXT,
            delivery_status TEXT,
            gps_match INTEGER,
            proof_of_delivery INTEGER,
            duplicate_event INTEGER,
            customer_confirmed INTEGER,
            delivery_distance_km FLOAT,
            risk_score FLOAT,
            risk_level TEXT
        )
    """)

    cur.execute("TRUNCATE TABLE deliveries")

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO deliveries VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, tuple(row))

conn.commit()
conn.close()

print("PostgreSQL loading completed!")
print("Records loaded:", len(df))
