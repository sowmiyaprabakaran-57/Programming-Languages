import pandas as pd
from sklearn.linear_model import LogisticRegression
claimants = pd.read_csv("D:\Machine Learning\claimants.csv") # Load the datasets
claimants.head()
claimants.drop(["CASENUM"],inplace=True , axis =1) # dropping the case number columns as it is not required
claimants.shape  #shaping the dataset
claimants = claimants.dropna()  # removing NA values in dataset
claimants.shape
x= claimants.iloc[:,1:]
y= claimants.iloc[:,0]
print(x.head())
print(y.head())
classifier = LogisticRegression()
classifier.fit(x,y)
y_pred = classifier.predict(x)  #predict for X dataset
y_pred
y_pred_df = pd.DataFrame({'actual':y,'predicted_prob':classifier.predict(x)})
y_pred_df.to_csv("logistics_results.csv")
import os
os.getcwd()


from sklearn.metrics import confusion_matrix  # Confusion matrix for the model accuracy
# Assuming y is the actual values and y_pred is the predicted values
conf_matrix = confusion_matrix(y, y_pred)
print(conf_matrix)

((381+395)/(381+197+123+395))*100

N = 381+197+123+395
tp = 381
fp = 197
fn = 123
tn = 395
accuracy = (tp+tn)/N
accuracy

#sens=tp/(tp+fn)-sensitivity
#spec=tp/(tp+fn)-specificity
#classification report
from sklearn.metrics import classification_report
print(classification_report(y,y_pred))
#Recall - Give us an idea about when its actually yes how often does it predict yes
#Precision -  Tell us about when it predict yes , how often it is correct
#F1 score -  It is the harmonic mean of precision and recall
#In recall - It has sensitivity(classified as 1) & specificity(classified as 0)


Precision = tp/(tp+fp)
Accuracy = (tp+tn)/(tp+tn+fp+fn)
Recall = tp / (tp+fn)


from sklearn.metrics import roc_curve
from sklearn.metrics import roc_auc_score

fpr,tpr,threshold = roc_curve(y,classifier.predict_proba(x)[:,1])

auc = roc_auc_score(y,y_pred)
print(auc)
import matplotlib.pyplot as plt
plt.plot(fpr,tpr,color='red',label='logit model(area=%0.2f)'%auc)
plt.plot([0,1],[0,1],'k--')
plt.xlabel('False Positive Rate or [1- True Negative Rate]')
plt.ylabel('True Positive Rate')