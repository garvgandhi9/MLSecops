# Simple UI for Data Drift Detection (Sugarcane Irrigation)
import tkinter as tk
import pandas as pd
from scipy.stats import ks_2samp


def check_drift():
    output.delete("1.0", tk.END)
    reference = pd.read_csv("reference_data.csv")
    current = pd.read_csv("new_data.csv")

    output.insert(tk.END, f"{'Feature':<15}{'Ref mean':>10}{'New mean':>10}{'p-value':>10}   Result\n")
    output.insert(tk.END, "-" * 60 + "\n")

    drifted = []
    for col in reference.columns:
        p = ks_2samp(reference[col], current[col]).pvalue
        res = "DRIFT" if p < 0.05 else "No drift"
        if p < 0.05:
            drifted.append(col)
        output.insert(tk.END, f"{col:<15}{reference[col].mean():>10.2f}{current[col].mean():>10.2f}{p:>10.4f}   {res}\n")

    output.insert(tk.END, f"\nDrifted features: {drifted if drifted else 'None'}\n")
    output.insert(tk.END, "Action: retrain the model" if drifted else "Action: no retraining needed")


root = tk.Tk()
root.title("Data Drift Detection")
root.geometry("560x300")

tk.Label(root, text="Sugarcane Irrigation - Data Drift Detection", font=("Arial", 13, "bold")).pack(pady=10)
tk.Label(root, text="Compares reference_data.csv with new_data.csv (KS test, p < 0.05 = drift)").pack()
tk.Button(root, text="Check Drift", command=check_drift, bg="lightgreen").pack(pady=8)

output = tk.Text(root, height=10, width=64, font=("Courier", 10))
output.pack()

root.mainloop()
