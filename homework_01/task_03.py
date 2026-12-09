
import numpy as np

# Example coefficient matrix
A = np.array([
    [2, 1, 3],
    [1, 2, 1],
    [3, 1, 2]
])

# Example vector of totals
b = np.array([130, 80, 110])

# Calculate determinant
determinant = np.linalg.det(A)

print("Coefficient matrix A:")
print(A)

print("\nVector b:")
print(b)

print(f"\nDeterminant: {determinant:.2f}")

# Check whether the system has a unique solution
if np.isclose(determinant, 0):
    print("The system does not have a unique solution.")
else:
    print("The system has a unique solution.")

    # Solve the system
    x = np.linalg.solve(A, b)

    print("\nSolution:")
    for i, value in enumerate(x, start=1):
        print(f"x{i} = {value:.2f}")

    # Verify the solution
    verification = A @ x

    print("\nVerification A @ x:")
    print(verification)

    print("\nExpected result:")
    print(b)

    print("\nVerification successful:",
          np.allclose(verification, b))
