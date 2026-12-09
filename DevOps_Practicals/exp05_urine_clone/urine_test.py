# Urine Test Health Monitoring System
# Checks basic urine test values against normal ranges

report = {
    "pH": 6.4,
    "specific_gravity": 1.032,
    "glucose": "Negative",
    "protein": "Trace",
    "wbc": 12,          # white blood cells per HPF
}

print("===== Urine Test Health Monitoring =====")
problems = []

if not (4.5 <= report["pH"] <= 8.0):
    problems.append("pH out of normal range")
if report["specific_gravity"] > 1.030:
    problems.append("High specific gravity - possible dehydration")
if report["glucose"] != "Negative":
    problems.append("Glucose present - check for diabetes")
if report["protein"] != "Negative":
    problems.append("Protein present - check kidney function")
if report["wbc"] > 5:
    problems.append("High WBC - possible infection")

for key, value in report.items():
    print(f"{key:<17}: {value}")

print()
if problems:
    print("Result: Needs attention")
    for p in problems:
        print(" -", p)
else:
    print("Result: All values normal")
