# import necessary Libraries 
from sklearn.ensemble import RandomForestClassifier 
from sklearn.datasets import load_iris 
from sklearn import metrics 
#Load the iris dataset 
iris=load_iris() 
X=iris.data 
Y=iris.target 
#Create a Random Forest classifier 
Rf=RandomForestClassifier(n_estimators=5) 
#Train the model 
Rf.fit(X, Y) 
# #Make prediction 
predictions = Rf.predict(X) 
#Print the predictions 
print(predictions)