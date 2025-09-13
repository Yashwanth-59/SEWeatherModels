# ===============================
# WEATHER MODELING (Agile Mode)
# ===============================

import matplotlib.pyplot as plt
import numpy as np

print("=== PLAN ===")
print("Quadratic formula: T(t) = a*t² + b*t + c\n")

a, b, c = 0.4, -2.5, 26

def quadratic_weather_model(time):
    return a * (time ** 2) + b * time + c

print("=== AGILE SPRINTS ===")
sprints = 2
check_hours = [0, 6, 12, 18, 24]

all_sprints = []
for sprint in range(1, sprints + 1):
    temps = [quadratic_weather_model(h) for h in check_hours]
    all_sprints.append(temps)
    
    print(f"Sprint {sprint}:")
    for h, t in zip(check_hours, temps):
        print(f"  Time: {h} hrs -> Temp: {t:.2f}°C")
    print("---")

hours = np.arange(0, 25, 1)
temps_curve = [quadratic_weather_model(h) for h in hours]

plt.figure(figsize=(8, 5))

plt.plot(hours, temps_curve, label="Model Curve")

for i, temps in enumerate(all_sprints, start=1):
    plt.plot(check_hours, temps, marker='o', label=f"Sprint {i}")

plt.title("Agile Mode - Weather Modeling")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()