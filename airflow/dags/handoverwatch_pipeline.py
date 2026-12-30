from datetime import datetime
from pathlib import Path

import pandas as pd
from airflow.sdk import dag, task

PROJECT = Path("/opt/airflow/handoverwatch")

@dag(
    dag_id="handoverwatch_delivery_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["HandoverWatch", "Logistics", "DataEngineering"],
)
def handoverwatch_pipeline():

    @task
    def check_dataset():
        file = PROJECT / "data/raw/deliveries.csv"
        if not file.exists():
            raise FileNotFoundError(file)
        print("Dataset records:", len(pd.read_csv(file)))

    @task
    def process_deliveries():
        from subprocess import run
        run(
            ["python", "src/processing/delivery_fallback.py"],
            cwd=PROJECT,
            check=True,
        )

    @task
    def detect_anomalies():
        from subprocess import run
        run(
            ["python", "src/ml/delivery_anomaly.py"],
            cwd=PROJECT,
            check=True,
        )

    @task
    def generate_report():
        df = pd.read_csv(PROJECT / "data/processed/ml_anomalies.csv")
        print("Total deliveries:", len(df))
        print("Anomalies:", (df["ml_verdict"] == "Anomaly").sum())

    check_dataset() >> process_deliveries() >> detect_anomalies() >> generate_report()

handoverwatch_pipeline()
