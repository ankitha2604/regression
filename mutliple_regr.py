import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    'Size': [500, 700, 1000, 1200, 1500],
    'Bedrooms': [1, 2, 2, 3, 3],
    'Rent': [5000, 7000, 10000, 12000, 15000]
}
df = pd.DataFrame(data)

# Single Linear Regression
X1 = df[['Size']]
y = df['Rent']
model1 = LinearRegression()
model1.fit(X1, y)
print("Single Linear Regression Prediction:", model1.predict([[1000]])[0])

# Multiple Linear Regression
X2 = df[['Size', 'Bedrooms']]
model2 = LinearRegression()
model2.fit(X2, y)
print("Multiple Linear Regression Prediction:", model2.predict([[1000, 3]])[0])