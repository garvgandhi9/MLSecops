# Simple UI client for the Heat Wave Prediction API
# Start the API first:  python app.py   (in another terminal)
import tkinter as tk
import requests

URL = "http://127.0.0.1:5000/predict"


def send():
    headers = {}
    if key_entry.get().strip():
        headers["x-api-key"] = key_entry.get().strip()
    try:
        data = {"max_temp": float(temp_entry.get()), "humidity": float(hum_entry.get())}
        r = requests.post(URL, json=data, headers=headers)
    except ValueError:
        show("Enter valid numbers", "red")
        return
    except requests.exceptions.ConnectionError:
        show("API is not running. Start it with: python app.py", "red")
        return

    if r.status_code == 200:
        show(f"Status {r.status_code} - AUTHORIZED\nPrediction: {r.json()['prediction']}", "green")
    else:
        show(f"Status {r.status_code} - UNAUTHORIZED\n{r.json()['error']}", "red")


def show(text, color):
    result.config(text=text, fg=color)


root = tk.Tk()
root.title("Heat Wave API Client")
root.geometry("400x280")

tk.Label(root, text="Heat Wave Prediction API", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="API key").grid(row=1, column=0, sticky="w", padx=15)
key_entry = tk.Entry(root, width=25)
key_entry.grid(row=1, column=1)

tk.Label(root, text="Max temp (C)").grid(row=2, column=0, sticky="w", padx=15)
temp_entry = tk.Entry(root, width=25)
temp_entry.insert(0, "43.5")
temp_entry.grid(row=2, column=1)

tk.Label(root, text="Humidity (%)").grid(row=3, column=0, sticky="w", padx=15)
hum_entry = tk.Entry(root, width=25)
hum_entry.insert(0, "30")
hum_entry.grid(row=3, column=1)

tk.Button(root, text="Send Request", command=send, bg="lightblue").grid(row=4, column=0, columnspan=2, pady=10)
result = tk.Label(root, text="Try: empty key, wrong key, heatwave-secret-123", font=("Arial", 11, "bold"))
result.grid(row=5, column=0, columnspan=2)

root.mainloop()
