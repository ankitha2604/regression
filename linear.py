import pandas as pd
from sklearn import linear_model
# Use the uploaded filename directly
df = pd.read_csv("crop.csv")
df.columns = df.columns.str.strip() # Strip whitespace from column names
x = df[['CROP YIELD']]
regr = linear_model.LinearRegression() # Corrected class name
y = df['RAINFALL']
regr.fit(x,y)
predicted1 = regr.predict([[90]])
predicted2 = regr.predict([[83]])
predicted3 = regr.predict([[93]])
print(predicted1)
print(predicted2)
print(predicted3)