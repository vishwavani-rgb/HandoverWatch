# HandoverWatch – Delivery Truth Engine

HandoverWatch is a data engineering and logistics monitoring project designed to identify suspicious delivery events, detect anomalies, and highlight high-risk deliveries using data processing, machine learning, and workflow orchestration.

## Project Overview

The project processes delivery records and analyses operational signals such as GPS matching, proof of delivery, duplicate events, customer confirmation, delivery distance, and risk scores.

It combines Python-based data processing, Isolation Forest anomaly detection, Apache Airflow orchestration, dbt transformations, a FastAPI backend, and a React dashboard.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python, SQL, TypeScript |
| Frontend | React, Vite |
| Backend | FastAPI, Uvicorn |
| Data Processing | Pandas |
| Machine Learning | Scikit-learn, Isolation Forest |
| Workflow Orchestration | Apache Airflow |
| Data Transformation | dbt |
| Containerization | Docker, Docker Compose |
| Data Storage | CSV datasets, PostgreSQL source model |

## Architecture

1. Raw delivery data is stored in `data/raw/`.
2. Python processing scripts prepare delivery records.
3. Isolation Forest identifies anomalous records.
4. Processed results are stored in `data/processed/`.
5. Apache Airflow orchestrates dataset validation, processing, anomaly detection, and reporting.
6. dbt applies SQL-based delivery verification rules.
7. FastAPI exposes summary, delivery, and anomaly endpoints.
8. The React dashboard displays delivery metrics and suspicious events.

## Machine Learning

HandoverWatch uses the Isolation Forest algorithm for unsupervised anomaly detection.

Features include:
- GPS match
- Proof of delivery
- Duplicate event
- Customer confirmation
- Delivery distance
- Risk score

The model uses a contamination parameter of 0.05 and classifies records as Normal or Anomaly.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API welcome message |
| `/summary` | Delivery, anomaly, and high-risk counts |
| `/deliveries` | All processed delivery records |
| `/anomalies` | Records classified as anomalies |

## Airflow Pipeline

DAG: `handoverwatch_delivery_pipeline`

Tasks:
1. `check_dataset`
2. `process_deliveries`
3. `detect_anomalies`
4. `generate_report`

The workflow is manually triggered.

## dbt Transformation

The `suspicious_deliveries` model identifies deliveries marked as Delivered but missing one or more verification signals:
- GPS match
- Proof of delivery
- Customer confirmation

These records receive a `MANUAL_VERIFICATION` verdict; other records receive `NORMAL`.

## Project Structure

```text
HandoverWatch/
├── airflow/
│   └── dags/
├── api/
├── dashboard/
│   └── src/
├── data/
│   ├── raw/
│   ├── processed/
│   └── azure_lake/
├── dbt/
│   └── models/
├── docs/
├── monitoring/
├── src/
│   ├── ml/
│   ├── processing/
│   └── ingestion/
├── tests/
├── docker-compose.yml
├── docker-compose-airflow.yaml
├── .gitignore
└── README.md
```

## Project Status

The React dashboard production build has been verified successfully. The API, ML script, Airflow DAG, and dbt model have been inspected. Full end-to-end deployment and testing are still to be completed.

## Disclaimer

This project uses synthetic delivery data for demonstration and portfolio purposes. It is not a production logistics platform.

---

**HandoverWatch | Data Engineering + Machine Learning + Logistics Analytics**