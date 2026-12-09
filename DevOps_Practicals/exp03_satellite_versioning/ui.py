# Simple UI for Satellite Monitoring System
import tkinter as tk


def check():
    output.delete("1.0", tk.END)
    try:
        battery = [float(x) for x in battery_entry.get().split(",")]
        temps = [float(x) for x in temp_entry.get().split(",")]
    except ValueError:
        output.insert(tk.END, "Enter numbers separated by commas")
        return

    output.insert(tk.END, f"Average battery: {sum(battery) / len(battery):.1f} %\n")
    if min(battery) < 80:
        output.insert(tk.END, "WARNING: battery is getting low\n")

    for i, t in enumerate(temps, start=1):
        if t > 30:
            output.insert(tk.END, f"WARNING: high temperature at reading {i} -> {t} C\n")
    output.insert(tk.END, "Check complete.")


root = tk.Tk()
root.title("Satellite Monitoring System")
root.geometry("420x330")

tk.Label(root, text="Satellite Monitoring System", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Battery levels % (comma separated):").pack()
battery_entry = tk.Entry(root, width=40)
battery_entry.insert(0, "87, 85, 82, 80, 78")
battery_entry.pack()

tk.Label(root, text="Temperatures C (comma separated):").pack()
temp_entry = tk.Entry(root, width=40)
temp_entry.insert(0, "21.5, 22.0, 35.8, 22.4, 21.9")
temp_entry.pack()

tk.Button(root, text="Check Satellite", command=check, bg="lightblue").pack(pady=8)

output = tk.Text(root, height=8, width=48)
output.pack()

root.mainloop()
