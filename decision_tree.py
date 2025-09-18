

import pandas as pd
from sklearn import tree
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt

df = pd.read_csv("Book1.csv")
d = {'UK': 0, 'USA': 1}
df['Nationality'] = df['Nationality'].map(d)
b = {'YES': 1, 'NO': 0}
df['Go'] = df['Go'].map(b)
features = ['Age', 'Experience', 'Rank', 'Nationality']
X = df[features]
y = df['Go']
dtree=DecisionTreeClassifier()
dtree=dtree.fit(X, y)
plt.figure(figsize=(23, 15))
tree.plot_tree(dtree, feature_names=features, filled=True)
plt.show()