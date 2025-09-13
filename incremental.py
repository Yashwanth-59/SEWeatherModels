# ===============================
# WEATHER MODELING (Incremental Mode)
# ===============================

import matplotlib.pyplot as plt
import numpy as np

# ----- PLAN -----
print("=== PLAN ===")
print("Quadratic formula: T(t) = a*t² + b*t + c\n")

a, b, c = 0.4, -2.5, 26

def quadratic_weather_model(time):
    return a * (time ** 2) + b * time + c

# ----- INCREMENTS -----
print("=== INCREMENTAL DEVELOPMENT ===")

increments = {
    "Increment 1": [0, 12, 24],
    "Increment 2": [0, 6, 12, 18, 24],
    "Increment 3": list(range(0, 25, 1))  # full day hourly
}

all_increments = {}
for name, hours in increments.items():
    temps = [quadratic_weather_model(h) for h in hours]
    all_increments[name] = (hours, temps)
    
    print(f"{name}:")
    for h, t in zip(hours, temps):
        print(f"  Time: {h} hrs -> Temp: {t:.2f}°C")
    print("---")

# ----- PLOTTING -----
plt.figure(figsize=(8, 5))

for name, (hours, temps) in all_increments.items():
    plt.plot(hours, temps, marker='o', label=name)

plt.title("Incremental Mode - Weather Modeling")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()