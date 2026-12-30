import shutil
from pathlib import Path

source = Path("data/raw/deliveries.csv")
destination = Path("data/azure_lake/bronze/deliveries.csv")

destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(source, destination)

print("Azure Data Lake local simulation completed!")
print("Bronze layer file:", destination)
print("Records:", sum(1 for _ in open(destination)) - 1)
