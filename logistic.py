import matplotlib.pyplot as plt
from scipy import stats

# Data
x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12, 9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

# Linear regression
slope, intercept, r, p, std_err = stats.linregress(x, y)

# Regression function
def myfunc(x):
    return slope * x + intercept

# Apply model
mymodel = list(map(myfunc, x))

# Plot
plt.scatter(x, y)
plt.plot(x, mymodel, color='red')  # Optional: add color for clarity
plt.title("Linear Regression Example")
plt.xlabel("x")
plt.ylabel("y")
plt.show()
