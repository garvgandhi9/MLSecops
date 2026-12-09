# Simple UI for Thermal Battery Monitoring
import tkinter as tk

MAX_SAFE_TEMP = 55


def check():
    try:
        temp = float(temp_entry.get())
    except ValueError:
        result.config(text="Enter a valid temperature", fg="red")
        return
    cell = cell_entry.get() or "Cell"
    if temp > MAX_SAFE_TEMP:
        result.config(text=f"{cell}: {temp} C -> OVERHEATING", fg="red")
    else:
        result.config(text=f"{cell}: {temp} C -> OK", fg="green")


root = tk.Tk()
root.title("Thermal Battery Monitoring")
root.geometry("340x220")

tk.Label(root, text="Thermal Battery Monitoring", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="Cell name").grid(row=1, column=0, sticky="w", padx=10)
cell_entry = tk.Entry(root)
cell_entry.insert(0, "Cell-1")
cell_entry.grid(row=1, column=1)

tk.Label(root, text="Temperature (C)").grid(row=2, column=0, sticky="w", padx=10)
temp_entry = tk.Entry(root)
temp_entry.insert(0, "61.3")
temp_entry.grid(row=2, column=1)

tk.Button(root, text="Check Cell", command=check, bg="khaki").grid(row=3, column=0, columnspan=2, pady=10)

result = tk.Label(root, text="", font=("Arial", 12, "bold"))
result.grid(row=4, column=0, columnspan=2)

root.mainloop()
