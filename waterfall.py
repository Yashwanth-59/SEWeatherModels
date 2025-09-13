# ===============================
# WEATHER MODELING (Waterfall Mode)
# ===============================

import matplotlib.pyplot as plt
import numpy as np

# ----- PHASE 1: PLAN -----
print("=== PHASE 1: PLAN ===")
print("We will use a quadratic formula to predict temperature across 24 hours:")
print("T(t) = a*t² + b*t + c")
print("Coefficients selected from historical data: a=0.4, b=-2.5, c=26\n")

a, b, c = 0.4, -2.5, 26

# ----- PHASE 2: DEVELOP -----
def quadratic_weather_model(time):
    """Predict temperature using quadratic equation."""
    return a * (time ** 2) + b * time + c

print("=== PHASE 2: DEVELOP ===")
print("Function quadratic_weather_model(t) implemented.\n")

# ----- PHASE 3: TEST -----
print("=== PHASE 3: TEST ===")
test_hours = [0, 6, 12, 18, 24]
for hour in test_hours:
    temp = quadratic_weather_model(hour)
    print(f"Time: {hour} hrs -> Predicted Temp: {temp:.2f}°C")
print()

# ----- PHASE 4: DELIVER -----
print("=== PHASE 4: DELIVER ===")
print("Final model results are visualized in a graph.\n")

# Generate time points
hours = np.arange(0, 25, 1)  # every hour from 0–24
temps = [quadratic_weather_model(t) for t in hours]

# Plotting
plt.figure(figsize=(8, 5))
plt.plot(hours, temps, 'bo-', label=f"T(t) = {a}t² + {b}t + {c}", linewidth=2, markersize=6)
plt.scatter(test_hours, [quadratic_weather_model(h) for h in test_hours],
            color="red", zorder=5, label="Test Points")

plt.title("Weather Modeling (Waterfall Mode)\nQuadratic Temperature Prediction", fontsize=14)
plt.xlabel("Time of Day (hours)")
plt.ylabel("Temperature (°C)")
plt.xticks(range(0, 25, 3))
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

# Save + Show
plt.savefig("waterfall_model_weather.png")
plt.show()