# Step 1: Import necessary libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score, roc_curve
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load the dataset (Pima Indians Diabetes Dataset as an example)
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 3: Data Preprocessing
# Check for missing values (if needed, you can fill missing values)
print("Missing values per column:\n", df.isnull().sum())

# Step 4: Handle missing values (if any) - in this case, none, but this is how to handle it.
# You could fill missing values with mean, median, or any imputation strategy.
# df.fillna(df.mean(), inplace=True)

# Step 5: Split the data into features and target
X = df.drop('Outcome', axis=1)  # Features
y = df['Outcome']               # Target (Outcome)

# Step 6: Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 7: Split the data into training and test sets (80-20 split)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 8: Model Selection and Training
# Using Random Forest Classifier as an example
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Step 9: Make predictions
y_pred = model.predict(X_test)
y_pred_prob = model.predict_proba(X_test)[:, 1]

# Step 10: Model Evaluation
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
conf_matrix = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(8,6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['No Diabetes', 'Diabetes'], yticklabels=['No Diabetes', 'Diabetes'])
plt.title('Confusion Matrix')
plt.ylabel('Actual Class')
plt.xlabel('Predicted Class')
plt.show()

# ROC-AUC Score and ROC Curve
roc_auc = roc_auc_score(y_test, y_pred_prob)
fpr, tpr, _ = roc_curve(y_test, y_pred_prob)

plt.figure(figsize=(8,6))
plt.plot(fpr, tpr, color='blue', label=f'ROC Curve (AUC = {roc_auc:.2f})')
plt.plot([0, 1], [0, 1], color='grey', linestyle='--')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.show()

# Step 11: Hyperparameter Tuning (Optional) - Example using Grid Search for Random Forest
# from sklearn.model_selection import GridSearchCV
# param_grid = {
#     'n_estimators': [100, 200, 300],
#     'max_depth': [None, 10, 20, 30],
#     'min_samples_split': [2, 5, 10]
# }
# grid_search = GridSearchCV(RandomForestClassifier(random_state=42), param_grid, cv=5, scoring='accuracy')
# grid_search.fit(X_train, y_train)
# print(f"Best Parameters: {grid_search.best_params_}")
# best_model = grid_search.best_estimator_

# Step 12: Deployment (Optional) - Use this trained model to predict on new patient data

# Example of predicting for a new patient
new_patient = np.array([[2, 120, 70, 25, 85, 33.6, 0.627, 45]])  # Example data point
new_patient_scaled = scaler.transform(new_patient)
new_prediction = model.predict(new_patient_scaled)
print(f"Prediction for new patient: {'Diabetic' if new_prediction[0] == 1 else 'Non-Diabetic'}")
