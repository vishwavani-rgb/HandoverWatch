import pandas as pd
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

app = FastAPI(title="HandoverWatch API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

df = pd.read_csv("data/processed/ml_anomalies.csv")

@app.get("/")
def home():
    return {"message": "HandoverWatch Delivery Truth Engine"}

@app.get("/summary")
def summary():
    return {
        "total_deliveries": len(df),
        "anomalies": int((df["ml_verdict"] == "Anomaly").sum()),
        "high_risk": int((df["risk_level"] == "High").sum())
    }

@app.get("/deliveries")
def deliveries():
    return df.to_dict(orient="records")

@app.get("/anomalies")
def anomalies():
    result = df[df["ml_verdict"] == "Anomaly"]
    return result.to_dict(orient="records")
