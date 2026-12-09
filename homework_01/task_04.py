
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
