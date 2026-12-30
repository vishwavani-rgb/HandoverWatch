
import json
import csv
from pathlib import Path
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "delivery-events",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="handoverwatch-consumer",
    consumer_timeout_ms=5000,
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

Path("data/processed").mkdir(parents=True, exist_ok=True)

events = [message.value for message in consumer]
consumer.close()

if events:
    with open("data/processed/kafka_deliveries.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=events[0].keys())
        writer.writeheader()
        writer.writerows(events)

print("Kafka Consumer completed!")
print("Events received:", len(events))
print("Saved to data/processed/kafka_deliveries.csv")
