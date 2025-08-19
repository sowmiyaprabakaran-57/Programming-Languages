import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score, classification_report

# Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")

# Split data into features and target
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train Linear Regression model
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

# Make predictions
y_pred_lr = lr_model.predict(X_test)
y_pred_lr = [1 if pred >= 0.5 else 0 for pred in y_pred_lr]  # Convert continuous to binary prediction

# Evaluate the model
accuracy_lr = accuracy_score(y_test, y_pred_lr)
print(f"Linear Regression Accuracy: {accuracy_lr * 100:.2f}%")

# Classification report
print("\nLinear Regression Classification Report:")
print(classification_report(y_test, y_pred_lr))

# Predict for a new patient
new_patient = pd.DataFrame([[2, 120, 70, 25, 85, 33.6, 0.627, 45]],
                           columns=['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'])
new_patient_scaled = scaler.transform(new_patient)
new_prediction_lr = lr_model.predict(new_patient_scaled)
new_prediction_lr = 1 if new_prediction_lr >= 0.5 else 0
print(f"Prediction for new patient using Linear Regression: {'Diabetic' if new_prediction_lr == 1 else 'Non-Diabetic'}")
