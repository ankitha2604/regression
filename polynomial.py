import numpy as np
import matplotlib.pyplot as plt

# Sample data (make sure x and y have the same length)
x = [1, 2, 3, 5, 6, 7, 8, 9, 12, 13, 14, 15, 16, 18, 19, 21]
y = [100, 90, 80, 60, 60, 55, 60, 55, 60, 65, 70, 70, 75, 72, 74, 76]

# Fit a 3rd-degree polynomial
mymodel = np.poly1d(np.polyfit(x, y, 3))

# Generate linearly spaced values for plotting the curve
myline = np.linspace(min(x), max(x), 100)

# Plot the original data and the polynomial regression curve
plt.scatter(x, y, color='blue', label='Data Points')
plt.plot(myline, mymodel(myline), color='red', label='Polynomial Fit (deg=3)')
plt.title("Polynomial Regression")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()