import numpy as np
import matplotlib.pyplot as plt

# Number of random points to generate
N = 10000

# Generate random points in a 2x2 square centered at origin
x = np.random.uniform(-1, 1, N)
y = np.random.uniform(-1, 1, N)

# Calculate distance from origin using: d = sqrt(x^2 + y^2)
dist = np.sqrt(x**2 + y**2)

# Check if points fall inside the unit circle (radius = 1)
inside = dist <= 1

# Estimate π using the formula: π ≈ 4 * (points_inside / total_points)
# This works because area_circle/area_square = πr²/(2r)² = π/4
pi_estimate = 4 * np.sum(inside) / N

print(f"Estimated π = {pi_estimate}")

# Visualization
plt.figure(figsize=(6, 6))
plt.scatter(x[inside], y[inside], color='blue', s=1, label='Inside Circle')
plt.scatter(x[~inside], y[~inside], color='red', s=1, label='Outside Circle')

# Draw circle outline
circle = plt.Circle((0, 0), 1, color='black', fill=False)
plt.gca().add_artist(circle)

plt.title(f"Monte Carlo π Estimation\nN = {N}, π ≈ {pi_estimate:.5f}")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.axis("equal")
plt.show()
