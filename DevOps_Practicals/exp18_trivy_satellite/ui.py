# Simple UI for the Satellite Monitoring app
# (Docker runs app.py in the terminal; this window is the same idea with a screen)
import tkinter as tk
import pandas as pd


def detect():
    output.delete("1.0", tk.END)
    try:
        readings = pd.Series([float(x) for x in entry.get().split(",")])
    except ValueError:
        output.insert(tk.END, "Enter numbers separated by commas")
        return

    mean, std = readings.mean(), readings.std()
    output.insert(tk.END, f"Mean: {mean:.2f}   Std: {std:.2f}\n\n")

    # a reading more than 2 standard deviations away from the mean is an anomaly
    z = (readings - mean) / std
    found = False
    for i, (val, score) in enumerate(zip(readings, z), start=1):
        if abs(score) > 2:
            output.insert(tk.END, f"ANOMALY at reading {i}: {val}  (z = {score:.2f})\n")
            found = True
    if not found:
        output.insert(tk.END, "No anomalies found")


root = tk.Tk()
root.title("Satellite Monitoring")
root.geometry("460x320")

tk.Label(root, text="Satellite Monitoring - Anomaly Detection", font=("Arial", 13, "bold")).pack(pady=10)
tk.Label(root, text="Temperature readings (comma separated):").pack()

entry = tk.Entry(root, width=55)
entry.insert(0, "22.1, 21.8, 22.4, 22.0, 39.5, 21.9, 22.3, 22.2, 21.7, 22.0")
entry.pack(pady=5)

tk.Button(root, text="Detect Anomalies", command=detect, bg="lightblue").pack(pady=5)

output = tk.Text(root, height=9, width=52)
output.pack(pady=5)

root.mainloop()
