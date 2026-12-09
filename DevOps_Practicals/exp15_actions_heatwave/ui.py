# Simple UI for Heat Wave Monitoring
# (GitHub Actions runs heatwave.py; this window is for running it locally)
import tkinter as tk

LIMIT = 40


def check():
    output.delete("1.0", tk.END)
    try:
        temps = [float(t) for t in entry.get().split(",")]
    except ValueError:
        output.insert(tk.END, "Enter numbers separated by commas")
        return

    alerts = [t for t in temps if t >= LIMIT]
    output.insert(tk.END, f"Average temperature: {sum(temps) / len(temps):.2f} C\n")
    output.insert(tk.END, f"Heat wave days: {len(alerts)}\n\n")
    if len(alerts) >= 3:
        output.insert(tk.END, "STATUS: Heat wave conditions this week")
    else:
        output.insert(tk.END, "STATUS: Normal week")


root = tk.Tk()
root.title("Heat Wave Weekly Status")
root.geometry("420x280")

tk.Label(root, text="Heat Wave Weekly Status", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(root, text="Temperatures for the week (comma separated):").pack()

entry = tk.Entry(root, width=45)
entry.insert(0, "38.5, 41.2, 43.0, 39.8, 44.6, 40.1, 36.9")
entry.pack(pady=5)

tk.Button(root, text="Get Status", command=check, bg="orange").pack(pady=5)

output = tk.Text(root, height=6, width=48)
output.pack(pady=5)

root.mainloop()
