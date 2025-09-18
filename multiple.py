#Multiple regression
import pandas as pd
from sklearn import linear_model
df=pd.read_csv("Book2.csv")
x=df[['Weight (kg)', 'Volume (cm³)']]
y=df['CO₂ (g/km)'] # Assuming this is the correct target column based on the data
regr=linear_model.LinearRegression()
regr.fit(x,y)
predictedC02 = regr.predict([[2300,1300]])
print(predictedC02)