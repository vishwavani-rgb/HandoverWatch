
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

n = 1000

df = pd.DataFrame({
    "delivery_id": [f"DEL-{i:04d}" for i in range(1, n + 1)],
    "customer_id": [f"CUST-{np.random.randint(100, 999)}" for _ in range(n)],
    "delivery_status": np.random.choice(
        ["Delivered", "In Transit", "Failed"],
        n,
        p=[0.75, 0.18, 0.07]
    ),
    "gps_match": np.random.choice([1, 0], n, p=[0.88, 0.12]),
    "proof_of_delivery": np.random.choice([1, 0], n, p=[0.85, 0.15]),
    "duplicate_event": np.random.choice([1, 0], n, p=[0.05, 0.95]),
    "customer_confirmed": np.random.choice([1, 0], n, p=[0.82, 0.18]),
    "delivery_distance_km": np.round(np.random.uniform(0.1, 25, n), 2)
})

df["risk_score"] = (
    (1 - df["gps_match"]) * 35
    + (1 - df["proof_of_delivery"]) * 30
    + df["duplicate_event"] * 20
    + (1 - df["customer_confirmed"]) * 15
)

df["risk_level"] = pd.cut(
    df["risk_score"],
    bins=[-1, 25, 55, 100],
    labels=["Low", "Medium", "High"]
)

output = Path("data/raw/deliveries.csv")
df.to_csv(output, index=False)

print("HandoverWatch dataset generated successfully!")
print(f"Total records: {len(df)}")
print("\nRisk distribution:")
print(df["risk_level"].value_counts())
print(f"\nSaved to: {output}")
