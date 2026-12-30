import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/raw/deliveries.csv")

features = [
    "gps_match",
    "proof_of_delivery",
    "duplicate_event",
    "customer_confirmed",
    "delivery_distance_km",
    "risk_score"
]

model = IsolationForest(contamination=0.05, random_state=42)
df["ml_result"] = model.fit_predict(df[features])
df["ml_verdict"] = df["ml_result"].map({
    1: "Normal",
    -1: "Anomaly"
})

df.to_csv("data/processed/ml_anomalies.csv", index=False)

print("HANDOVERWATCH ML ANOMALY DETECTION")
print("Total records:", len(df))
print("Anomalies detected:", (df["ml_verdict"] == "Anomaly").sum())
print("Saved: data/processed/ml_anomalies.csv")
