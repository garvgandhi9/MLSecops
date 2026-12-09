# Thermal Battery Monitoring
# Flags battery cells that are running too hot

cell_temps = {"Cell-1": 38.2, "Cell-2": 45.7, "Cell-3": 61.3, "Cell-4": 40.1}
MAX_SAFE_TEMP = 55

print("===== Thermal Battery Monitoring =====")
for cell, temp in cell_temps.items():
    status = "OVERHEATING" if temp > MAX_SAFE_TEMP else "OK"
    print(f"{cell}: {temp} C -> {status}")
