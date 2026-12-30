
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw/deliveries.csv")

df["delivery_verdict"] = "Normal"

suspicious = (
    (df["delivery_status"] == "Delivered")
    & (
        (df["gps_match"] == 0)
        | (df["proof_of_delivery"] == 0)
        | (df["customer_confirmed"] == 0)
    )
)

df.loc[suspicious, "delivery_verdict"] = "Suspicious"

report = df[
    (df["delivery_verdict"] == "Suspicious")
    | (df["risk_level"] == "High")
].copy()

Path("data/processed").mkdir(parents=True, exist_ok=True)
report.to_csv("data/processed/suspicious_deliveries.csv", index=False)

print("HANDOVERWATCH DELIVERY TRUTH ENGINE")
print("Total deliveries:", len(df))
print("Suspicious deliveries:", (df["delivery_verdict"] == "Suspicious").sum())
print("High-risk records:", (df["risk_level"] == "High").sum())
print("Report saved successfully!")
