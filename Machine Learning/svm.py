import pandas as pd
from sklearn.datasets import load_iris
iris = load_iris()

print(iris.feature_names)

print(iris.target)
print(iris.target_names)
#converting in to df
df = pd.DataFrame(data = iris.data, columns = iris.feature_names)
df.head()
#Adding column to iris df
df['target']=iris.target

df[df.target==1].head()

df[df.target==2].head()
#Adding target column to df
df['flower_name']=df.target.apply(lambda x:iris.target_names[x])
print(df.head())

df[45:55]

df0 = df[:50]
df1 = df[50:100]
df2 = df[100:]

import matplotlib.pyplot as plt
#%matplotlib inline

plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.scatter(df0['sepal length (cm)'],df0['sepal width (cm)'],color ="green", marker = '+')
plt.scatter(df1['sepal length (cm)'],df1['sepal width (cm)'],color = "blue",marker = '.')

plt.xlabel('Petal Length')
plt.ylabel('Petal Width')
plt.scatter(df0['petal length (cm)'],df0['petal width (cm)'],color = "green" , marker = '+')
plt.scatter(df1['petal length (cm)'],df1['petal width (cm)'],color = "blue", marker ='.')


from sklearn.model_selection import train_test_split
x= df.drop(['target','flower_name'],axis='columns')
y= df.target
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2)
print(len(x_train))
print(len(x_test))
 

 #Model Fit and Validation

from sklearn.svm import SVC
model =SVC()
print(model.fit(x_train,y_train))

print(model.score(x_test,y_test))

model.predict([[13,15,11,12]])

