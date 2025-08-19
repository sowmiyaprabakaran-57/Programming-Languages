import pandas as pd
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree
from sklearn.metrics import classification_report
from sklearn import preprocessing

#from sklearn.dataset import load_iris
#iris = load_iris()
#import some data to play with
iris = pd.read_csv("D:\Machine Learning\Iris.csv",index_col=0)
iris



#complete iris dataset
label_encoder = preprocessing.LabelEncoder()
iris['Species']= label_encoder.fit_transform(iris['Species'])

x= iris.iloc[:,0:4]
y= iris['Species']

print(x)

print(y.unique())
print(iris.Species.value_counts())

print(iris['Species'].unique())

colnames = list(iris.columns)
print(colnames)

x_train,x_text,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=40)

print(len(x_train),len(x_text))

#Building Decision Tree Classifier using Entropy Criteria 
model = DecisionTreeClassifier(criterion = 'entropy',max_depth = 3)
print(model.fit(x_train,y_train))

DecisionTreeClassifier(criterion='entropy',max_depth=3)
print(tree.plot_tree(model))

fn = ['Sepal length(cm)','Sepal width(cm)','Petal length (cm)','Petal width (cm)']
cn = ['setosa','versicolor','virginica']
fig,axes = plt.subplots(nrows=1,ncols=1,figsize=(4,4),dpi = 300)
tree.plot_tree(model,feature_names=fn,class_names=cn,filled=True)
     
