# Data Drift Detection for Sugarcane Irrigation Prediction model
# Compares reference (training) data with new incoming data using the KS test
import pandas as pd
from scipy.stats import ks_2samp

reference = pd.read_csv("reference_data.csv")   # data the model was trained on
current = pd.read_csv("new_data.csv")           # new data coming from the field

print("Reference data:", reference.shape, "  New data:", current.shape)
print("\n{:<15}{:>10}{:>10}{:>10}   {}".format("Feature", "Ref mean", "New mean", "p-value", "Result"))
print("-" * 60)

drifted = []
for col in reference.columns:
    stat, p_value = ks_2samp(reference[col], current[col])
    # p-value < 0.05 means the two distributions are significantly different
    result = "DRIFT DETECTED" if p_value < 0.05 else "No drift"
    if p_value < 0.05:
        drifted.append(col)
    print("{:<15}{:>10.2f}{:>10.2f}{:>10.4f}   {}".format(
        col, reference[col].mean(), current[col].mean(), p_value, result))

print("\nDrifted features:", drifted if drifted else "None")
share = len(drifted) / len(reference.columns) * 100
print(f"Share of drifted features: {share:.0f}%")

if drifted:
    print("Action: model should be retrained with the new data.")
else:
    print("Action: model is fine, no retraining needed.")
