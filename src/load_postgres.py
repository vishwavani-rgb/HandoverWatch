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

df = pd.read_csv("data/processed/kafka_deliveries.csv")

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

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO deliveries VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (delivery_id) DO UPDATE SET
                customer_id = EXCLUDED.customer_id,
                delivery_status = EXCLUDED.delivery_status,
                gps_match = EXCLUDED.gps_match,
                proof_of_delivery = EXCLUDED.proof_of_delivery,
                duplicate_event = EXCLUDED.duplicate_event,
                customer_confirmed = EXCLUDED.customer_confirmed,
                delivery_distance_km = EXCLUDED.delivery_distance_km,
                risk_score = EXCLUDED.risk_score,
                risk_level = EXCLUDED.risk_level
        """, tuple(row))

conn.commit()
conn.close()

print("Kafka to PostgreSQL loading completed!")
print("Records processed:", len(df))
