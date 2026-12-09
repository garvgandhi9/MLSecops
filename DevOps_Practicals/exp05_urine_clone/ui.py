# Simple UI for Urine Test Health Monitoring System
import tkinter as tk


def check():
    output.delete("1.0", tk.END)
    try:
        ph = float(ph_entry.get())
        sg = float(sg_entry.get())
        wbc = float(wbc_entry.get())
    except ValueError:
        output.insert(tk.END, "Enter valid numbers for pH, specific gravity and WBC")
        return

    problems = []
    if not (4.5 <= ph <= 8.0):
        problems.append("pH out of normal range")
    if sg > 1.030:
        problems.append("High specific gravity - possible dehydration")
    if glucose.get() != "Negative":
        problems.append("Glucose present - check for diabetes")
    if protein.get() != "Negative":
        problems.append("Protein present - check kidney function")
    if wbc > 5:
        problems.append("High WBC - possible infection")

    if problems:
        output.insert(tk.END, "Result: Needs attention\n")
        for p in problems:
            output.insert(tk.END, " - " + p + "\n")
    else:
        output.insert(tk.END, "Result: All values normal")


root = tk.Tk()
root.title("Urine Test Health Monitoring")
root.geometry("420x380")

tk.Label(root, text="Urine Test Health Monitoring", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="pH").grid(row=1, column=0, sticky="w", padx=10)
ph_entry = tk.Entry(root)
ph_entry.insert(0, "6.4")
ph_entry.grid(row=1, column=1)

tk.Label(root, text="Specific gravity").grid(row=2, column=0, sticky="w", padx=10)
sg_entry = tk.Entry(root)
sg_entry.insert(0, "1.020")
sg_entry.grid(row=2, column=1)

tk.Label(root, text="Glucose").grid(row=3, column=0, sticky="w", padx=10)
glucose = tk.StringVar(value="Negative")
tk.OptionMenu(root, glucose, "Negative", "Trace", "Positive").grid(row=3, column=1, sticky="w")

tk.Label(root, text="Protein").grid(row=4, column=0, sticky="w", padx=10)
protein = tk.StringVar(value="Negative")
tk.OptionMenu(root, protein, "Negative", "Trace", "Positive").grid(row=4, column=1, sticky="w")

tk.Label(root, text="WBC (per HPF)").grid(row=5, column=0, sticky="w", padx=10)
wbc_entry = tk.Entry(root)
wbc_entry.insert(0, "3")
wbc_entry.grid(row=5, column=1)

tk.Button(root, text="Check Report", command=check, bg="lightyellow").grid(row=6, column=0, columnspan=2, pady=10)

output = tk.Text(root, height=7, width=48)
output.grid(row=7, column=0, columnspan=2, padx=10)

root.mainloop()
