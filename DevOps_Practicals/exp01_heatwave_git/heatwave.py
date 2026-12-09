# Heat Wave Monitoring System
# Checks the daily maximum temperature and flags heat wave days

temperatures = {
    "Monday": 38.5,
    "Tuesday": 41.2,
    "Wednesday": 43.0,
    "Thursday": 39.8,
    "Friday": 44.6,
    "Saturday": 40.1,
    "Sunday": 36.9,
}

HEAT_WAVE_LIMIT = 40  # in degree Celsius

print("===== Heat Wave Monitoring System =====")
hot_days = 0

for day, temp in temperatures.items():
    if temp >= HEAT_WAVE_LIMIT:
        status = "HEAT WAVE ALERT"
        hot_days += 1
    else:
        status = "Normal"
    print(f"{day:<10} {temp} C  ->  {status}")

print("\nHighest temperature:", max(temperatures.values()), "C")
print("Total heat wave days:", hot_days)
