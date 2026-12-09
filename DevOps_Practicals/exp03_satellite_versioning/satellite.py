# Satellite Monitoring System
# Reads battery levels of the satellite and shows the average

battery_levels = [87, 85, 82, 80, 78]   # in percent

print("===== Satellite Monitoring System =====")
print("Battery readings:", battery_levels)
print("Average battery level:", sum(battery_levels) / len(battery_levels), "%")
