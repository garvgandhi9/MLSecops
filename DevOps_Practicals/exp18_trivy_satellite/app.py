# Satellite Monitoring Application (runs inside Docker)
import numpy as np
import pandas as pd

print("===== Satellite Monitoring Application =====")
print("numpy version :", np.__version__)
print("pandas version:", pd.__version__)

# simulate 50 telemetry readings
np.random.seed(10)
data = pd.DataFrame({
    "battery_voltage": np.random.normal(28, 0.4, 50).round(2),
    "temperature": np.random.normal(22, 1.2, 50).round(2),
})
# insert some faulty readings
data.loc[12, "temperature"] = 39.5
data.loc[30, "battery_voltage"] = 24.0

# z-score anomaly detection
for col in data.columns:
    z = (data[col] - data[col].mean()) / data[col].std()
    anomalies = data[abs(z) > 3]
    print(f"\n{col}: mean = {data[col].mean():.2f}")
    if anomalies.empty:
        print("  No anomalies")
    else:
        for idx, val in anomalies[col].items():
            print(f"  ANOMALY at reading {idx}: {val}")

print("\nSatellite monitoring completed - container executed successfully.")
