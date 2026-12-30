
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = (
    SparkSession.builder
    .appName("HandoverWatch-DeliveryTruthEngine")
    .master("local[*]")
    .getOrCreate()
)

df = spark.read.csv(
    "data/raw/deliveries.csv",
    header=True,
    inferSchema=True
)

# Detect suspicious delivery confirmations
result = df.withColumn(
    "delivery_verdict",
    when(
        (col("delivery_status") == "Delivered")
        & (
            (col("gps_match") == 0)
            | (col("proof_of_delivery") == 0)
            | (col("customer_confirmed") == 0)
        ),
        "Suspicious"
    ).otherwise("Normal")
)

# Select high-risk deliveries
suspicious = result.filter(
    (col("delivery_verdict") == "Suspicious")
    | (col("risk_level") == "High")
)

suspicious.toPandas().to_csv(
    "data/processed/suspicious_deliveries.csv",
    index=False
)

print("HANDOVERWATCH DELIVERY TRUTH ENGINE")
print("----------------------------------")
print("Total deliveries:", result.count())
print("Suspicious deliveries:", suspicious.count())

result.groupBy("delivery_verdict").count().show()

spark.stop()
