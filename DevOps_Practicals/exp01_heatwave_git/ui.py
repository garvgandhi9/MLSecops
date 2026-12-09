# Simple UI for Heat Wave Monitoring System
import tkinter as tk

LIMIT = 40


def check():
    output.delete("1.0", tk.END)
    try:
        temps = [float(t) for t in entry.get().split(",")]
    except ValueError:
        output.insert(tk.END, "Please enter numbers separated by commas")
        return

    hot = 0
    for i, t in enumerate(temps, start=1):
        status = "HEAT WAVE ALERT" if t >= LIMIT else "Normal"
        if t >= LIMIT:
            hot += 1
        output.insert(tk.END, f"Day {i}: {t} C -> {status}\n")
    output.insert(tk.END, f"\nHighest: {max(temps)} C\nHeat wave days: {hot}")


root = tk.Tk()
root.title("Heat Wave Monitoring System")
root.geometry("420x360")

tk.Label(root, text="Heat Wave Monitoring System", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(root, text="Enter daily max temperatures (comma separated):").pack()

entry = tk.Entry(root, width=45)
entry.insert(0, "38.5, 41.2, 43.0, 39.8, 44.6, 40.1, 36.9")
entry.pack(pady=5)

tk.Button(root, text="Check", command=check, bg="orange").pack(pady=5)

output = tk.Text(root, height=12, width=48)
output.pack(pady=5)

root.mainloop()
