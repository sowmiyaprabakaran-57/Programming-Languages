import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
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

# Dictionary to store models and their names
models = {
    'Linear Regression': LinearRegression(),
    'Logistic Regression': LogisticRegression(),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'SVM': SVC(random_state=42),
    'Naive Bayes': GaussianNB(),
    'KNN': KNeighborsClassifier(),
    'Random Forest': RandomForestClassifier(random_state=42)
}

# Train and evaluate each model
for name, model in models.items():
    print(f"\nTraining {name} model...")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    if name == 'Linear Regression':
        # Convert continuous to binary prediction for Linear Regression
        y_pred = [1 if pred >= 0.5 else 0 for pred in y_pred]
    
    accuracy = accuracy_score(y_test, y_pred)
    print(f"{name} Accuracy: {accuracy * 100:.2f}%")
    print(f"\n{name} Classification Report:")
    print(classification_report(y_test, y_pred))

# Predict for a new patient
new_patient = pd.DataFrame([[2, 120, 70, 25, 85, 33.6, 0.627, 45]], 
                           columns=['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'])
new_patient_scaled = scaler.transform(new_patient)

print("\nPredictions for the new patient:")
for name, model in models.items():
    new_prediction = model.predict(new_patient_scaled)
    if name == 'Linear Regression':
        new_prediction = 1 if new_prediction >= 0.5 else 0
    print(f"{name}: {'Diabetic' if new_prediction == 1 else 'Non-Diabetic'}")

# K-Means Clustering
print("\nTraining K-Means model (for clustering)...")
kmeans_model = KMeans(n_clusters=2, random_state=42)
kmeans_model.fit(X_train)
kmeans_clusters = kmeans_model.predict(X_test)
print("\nK-Means Cluster Labels (for Test Data):")
print(kmeans_clusters)

# K-Means prediction for new patient
new_patient_cluster = kmeans_model.predict(new_patient_scaled)
print(f"K-Means Cluster for new patient: Cluster {new_patient_cluster[0]}")
