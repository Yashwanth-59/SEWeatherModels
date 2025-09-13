# ===============================
# WEATHER MODELING (Iterative Mode)
# ===============================

import matplotlib.pyplot as plt
import numpy as np

# ----- PHASE 1: PLAN -----
print("=== PHASE 1: PLAN ===")
print("We will use the same quadratic formula to predict temperature:")
print("T(t) = a*t² + b*t + c")
print("Coefficients: a=0.4, b=-2.5, c=26\n")

a, b, c = 0.4, -2.5, 26

# ----- PHASE 2: DEVELOP -----
def quadratic_weather_model(time):
    """Predict temperature using quadratic equation."""
    return a * (time ** 2) + b * time + c

print("=== PHASE 2: DEVELOP ===")
print("Function quadratic_weather_model(t) implemented.\n")

# ----- PHASE 3 & 4: ITERATIVE CYCLES -----
iterations = 3
check_hours = [0, 12, 24]

print("=== ITERATIVE CYCLES ===")
all_iterations = []
for iteration in range(1, iterations + 1):
    temps = [quadratic_weather_model(h) for h in check_hours]
    all_iterations.append(temps)
    
    print(f"Iteration {iteration}:")
    for h, t in zip(check_hours, temps):
        print(f"  Time: {h} hrs -> Temp: {t:.2f}°C")
    print("---")

# Generate time points for smooth curve
hours = np.arange(0, 25, 1)
temps_curve = [quadratic_weather_model(t) for t in hours]

# ----- PLOTTING -----
plt.figure(figsize=(8, 5))

# Full curve (for reference)
plt.plot(hours, temps_curve, 'lightblue', linewidth=2, label="Model Curve")

# Iteration points
for i, temps in enumerate(all_iterations, start=1):
    plt.plot(check_hours, temps, marker='o', label=f"Iteration {i}")

plt.title("Weather Modeling (Iterative Mode)\nQuadratic Temperature Prediction", fontsize=14)
plt.xlabel("Time of Day (hours)")
plt.ylabel("Temperature (°C)")
plt.xticks(range(0, 25, 3))
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

# Save + Show
plt.savefig("iterative_model_weather.png")
plt.show()