
import json
import pandas as pd
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

df = pd.read_csv("data/raw/deliveries.csv")

for _, row in df.head(20).iterrows():
    event = row.to_dict()
    producer.send("delivery-events", value=event)

producer.flush()
producer.close()

print("Kafka producer completed!")
print("20 delivery events sent successfully.")
