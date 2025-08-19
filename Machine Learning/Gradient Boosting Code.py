# Import necessary libraries
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

# Step 1: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 2: Split the data into features and target
X = df.drop('Outcome', axis=1)  # Features
y = df['Outcome']               # Target (Outcome)

# Step 3: Feature scaling (Standardization)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 5: Initialize the Gradient Boosting model
gb_model = GradientBoostingClassifier(random_state=42)

# Step 6: Train the Gradient Boosting model
gb_model.fit(X_train, y_train)

# Step 7: Make predictions on the test data
y_pred_gb = gb_model.predict(X_test)

# Step 8: Evaluate the model
accuracy_gb = accuracy_score(y_test, y_pred_gb)
print(f"Gradient Boosting Accuracy: {accuracy_gb * 100:.2f}%")

# Classification report
print("\nGradient Boosting Classification Report:")
print(classification_report(y_test, y_pred_gb))

# Step 9: Predict for a new patient (keeping it as a DataFrame)
new_patient = pd.DataFrame([[2, 120, 70, 25, 85, 33.6, 0.627, 45]], 
                            columns=['Pregnancies', 'Glucose', 'BloodPressure', 
                                     'SkinThickness', 'Insulin', 'BMI', 
                                     'DiabetesPedigreeFunction', 'Age'])

# Feature scaling for the new patient
new_patient_scaled = scaler.transform(new_patient)

# Prediction using Gradient Boosting
new_prediction_gb = gb_model.predict(new_patient_scaled)
print(f"\nPrediction for new patient using Gradient Boosting: {'Diabetic' if new_prediction_gb[0] == 1 else 'Non-Diabetic'}")
