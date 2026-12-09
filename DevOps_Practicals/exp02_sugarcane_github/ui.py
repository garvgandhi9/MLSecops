# Simple UI for Sugarcane Irrigation Prediction System
import tkinter as tk


def needs_irrigation(soil_moisture, temperature, rainfall):
    if rainfall > 10:
        return "No"
    if soil_moisture < 35:
        return "Yes"
    if soil_moisture < 50 and temperature > 33:
        return "Yes"
    return "No"


def predict():
    try:
        m = float(moisture.get())
        t = float(temp.get())
        r = float(rain.get())
    except ValueError:
        result.config(text="Enter valid numbers", fg="red")
        return
    ans = needs_irrigation(m, t, r)
    color = "blue" if ans == "Yes" else "green"
    result.config(text=f"Irrigation needed: {ans}", fg=color)


root = tk.Tk()
root.title("Sugarcane Irrigation Prediction")
root.geometry("350x260")

tk.Label(root, text="Sugarcane Irrigation Prediction", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="Soil moisture (%)").grid(row=1, column=0, sticky="w", padx=10)
moisture = tk.Entry(root)
moisture.insert(0, "28")
moisture.grid(row=1, column=1)

tk.Label(root, text="Temperature (C)").grid(row=2, column=0, sticky="w", padx=10)
temp = tk.Entry(root)
temp.insert(0, "31")
temp.grid(row=2, column=1)

tk.Label(root, text="Rainfall (mm)").grid(row=3, column=0, sticky="w", padx=10)
rain = tk.Entry(root)
rain.insert(0, "0")
rain.grid(row=3, column=1)

tk.Button(root, text="Predict", command=predict, bg="lightgreen").grid(row=4, column=0, columnspan=2, pady=10)

result = tk.Label(root, text="", font=("Arial", 12, "bold"))
result.grid(row=5, column=0, columnspan=2)

root.mainloop()
