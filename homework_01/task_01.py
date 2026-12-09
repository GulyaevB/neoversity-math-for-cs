
import numpy as np

# Original image matrix
M = np.array([
    [100, 150, 200],
    [50, 100, 150],
    [0, 50, 100]
])

# Effect matrix
E = np.array([
    [20, 30, 40],
    [10, 20, 30],
    [5, 10, 15]
])

# 1. Contrast adjustment
contrast = 0.5 * M

# 2. Brightness correction
brightness = M + 25

# 3. Image blending
blending = 0.8 * M + 0.2 * E

# Display the results
print("Original image:")
print(M)

print("\nEffect matrix:")
print(E)

print("\n1. Contrast adjustment:")
print(contrast)

print("\n2. Brightness correction:")
print(brightness)

print("\n3. Image blending:")
print(blending)

# Expected analytical results
expected_contrast = np.array([
    [50, 75, 100],
    [25, 50, 75],
    [0, 25, 50]
])

expected_brightness = np.array([
    [125, 175, 225],
    [75, 125, 175],
    [25, 75, 125]
])

expected_blending = np.array([
    [84, 126, 168],
    [42, 84, 126],
    [1, 42, 83]
])

# Verify the results
print("\nVerification:")
print("Contrast:", np.allclose(contrast, expected_contrast))
print("Brightness:", np.allclose(brightness, expected_brightness))
print("Blending:", np.allclose(blending, expected_blending))
