# HandoverWatch – Delivery Truth Engine

A logistics data engineering portfolio project for monitoring delivery events, identifying anomalies, and flagging suspicious deliveries.

## Technology Stack

- Python and Pandas
- Apache Kafka
- PostgreSQL
- Scikit-learn (Isolation Forest)
- Apache Airflow
- dbt and SQL
- FastAPI
- React, TypeScript and Vite
- Docker

## Project Workflow

1. Read and process delivery records using Python.
2. Publish delivery events to Kafka.
3. Consume Kafka events and save them as processed CSV data.
4. Load Kafka records into PostgreSQL using conflict-safe upserts.
5. Detect unusual delivery patterns using Isolation Forest.
6. Apply SQL verification rules using dbt.
7. Orchestrate processing and reporting tasks using Airflow.
8. Expose metrics through FastAPI.
9. Display delivery metrics and anomalies in a React dashboard.

## Verification

Successfully tested:
- React production build.
- FastAPI summary endpoint.
- Kafka producer and consumer.
- 20 Kafka records saved and verified.
- 20 matching Kafka records found in PostgreSQL.
- Existing PostgreSQL records preserved.
- Airflow DAG execution.
- dbt connection and model execution.

Note: Components have been tested individually and Kafka-to-PostgreSQL ingestion has been verified. Full automated orchestration across all components remains future work.

## Machine Learning

Uses the unsupervised Isolation Forest algorithm to identify anomalous delivery patterns based on GPS matching, proof of delivery, duplicate events, customer confirmation, distance and risk score.

## API Endpoints

- `/` – API welcome message
- `/summary` – Delivery and anomaly metrics
- `/deliveries` – Delivery records
- `/anomalies` – Detected anomalies

## Airflow DAG

`handoverwatch_delivery_pipeline`

Tasks: dataset validation, delivery processing, anomaly detection and report generation.

## dbt Model

`suspicious_deliveries` identifies delivered records requiring manual verification.

## Project Structure

- `api/` – FastAPI backend
- `airflow/` – Airflow DAGs
- `dashboard/` – React dashboard
- `data/` – Raw and processed datasets
- `dbt/` – SQL transformation models
- `src/` – Ingestion, processing and ML scripts
- `tests/` – Tests

## Disclaimer

Uses synthetic delivery data for demonstration and portfolio purposes. Not a production logistics platform.

---

HandoverWatch | Data Engineering + Machine Learning
