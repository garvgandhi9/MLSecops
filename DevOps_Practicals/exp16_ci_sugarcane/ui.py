# Simple UI for Sugarcane Irrigation Prediction (uses the function from irrigation.py)
import tkinter as tk
from irrigation import predict_irrigation, predict_file


def predict_one():
    try:
        ans = predict_irrigation(float(moisture.get()), float(temp.get()), float(rain.get()))
    except ValueError:
        output.delete("1.0", tk.END)
        output.insert(tk.END, "Enter valid numbers")
        return
    output.delete("1.0", tk.END)
    output.insert(tk.END, f"Irrigation needed: {ans}")


def predict_all():
    output.delete("1.0", tk.END)
    output.insert(tk.END, predict_file("fields.csv").to_string(index=False))


root = tk.Tk()
root.title("Sugarcane Irrigation Prediction")
root.geometry("440x380")

tk.Label(root, text="Sugarcane Irrigation Prediction", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="Soil moisture (%)").grid(row=1, column=0, sticky="w", padx=15)
moisture = tk.Entry(root)
moisture.insert(0, "45")
moisture.grid(row=1, column=1)
tk.Label(root, text="Temperature (C)").grid(row=2, column=0, sticky="w", padx=15)
temp = tk.Entry(root)
temp.insert(0, "36")
temp.grid(row=2, column=1)
tk.Label(root, text="Rainfall (mm)").grid(row=3, column=0, sticky="w", padx=15)
rain = tk.Entry(root)
rain.insert(0, "0")
rain.grid(row=3, column=1)

tk.Button(root, text="Predict", command=predict_one, bg="lightgreen").grid(row=4, column=0, pady=10)
tk.Button(root, text="Predict all fields (fields.csv)", command=predict_all).grid(row=4, column=1, pady=10)

output = tk.Text(root, height=10, width=50, font=("Courier", 10))
output.grid(row=5, column=0, columnspan=2, padx=10)

root.mainloop()
