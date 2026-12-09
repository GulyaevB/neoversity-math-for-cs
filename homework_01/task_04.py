
import numpy as np

# Input data
t = np.array([1, 2, 3, 4, 5])
y = np.array([22, 28, 37, 45, 53])

# Create coefficient matrix
A = np.column_stack((t, np.ones(len(t))))

print("Time:", t)
print("CPU load:", y)

print("\nCoefficient matrix A:")
print(A)

# Least squares method
coefficients = np.linalg.lstsq(A, y, rcond=None)[0]

k, b = coefficients

# Predict CPU load for hour 6
prediction = k * 6 + b

# Display results
print("\nLeast squares results:")
print(f"k = {k:.2f}")
print(f"b = {b:.2f}")

print(f"\nTrend equation: y = {k:.2f}t + {b:.2f}")
print(f"CPU load at hour 6: {prediction:.2f}%")




# Bonus task: normal equations
print("\nBonus task: Normal equations")

ATA = A.T @ A
ATy = A.T @ y

print("\nA.T @ A:")
print(ATA)

print("\nA.T @ y:")
print(ATy)

# Solve normal equations
normal_coefficients = np.linalg.solve(ATA, ATy)

k_normal, b_normal = normal_coefficients

# Calculate prediction
normal_prediction = k_normal * 6 + b_normal

print("\nNormal equations results:")
print(f"k = {k_normal:.2f}")
print(f"b = {b_normal:.2f}")
print(f"CPU load at hour 6: {normal_prediction:.2f}%")

# Compare both methods
print("\nVerification:")
print(
    "Coefficients match:",
    np.allclose(coefficients, normal_coefficients)
)

print(
    "Predictions match:",
    np.isclose(prediction, normal_prediction)
)




# Trend visualization
import matplotlib.pyplot as plt

trend_t = np.arange(1, 7)
trend_y = k * trend_t + b

plt.scatter(t, y, label="Actual CPU load")
plt.plot(trend_t, trend_y, label="Linear trend")

plt.scatter(
    6,
    prediction,
    label="Prediction"
)

plt.xlabel("Time (hours)")
plt.ylabel("CPU load (%)")
plt.title("CPU Load Trend Prediction")
plt.legend()
plt.grid(True)
plt.show()
