import numpy as np

dem = np.array([
[120, 125, 130, 128, 122],
[118, 135, 150, 140, 125],
[115, 140, 165, 145, 128],
[110, 128, 138, 132, 120],
])

dy, dx = np.gradient(dem, 30)
slope = np.sqrt(dx * dx + dy * dy)
slope_deg = np.degrees(np.arctan(slope))

print(np.round(slope_deg, 1))
print("Max slope:", round(slope_deg.max(), 1), "degrees")
print("Mean slope:", round(slope_deg.mean(), 1), "degrees")
print("Steep cells (over 30 degrees):", (slope_deg > 30).sum())
