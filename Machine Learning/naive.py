import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay, classification_report

# Step 1: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 2: Split data into features and target
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Step 3: Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 5: Create and train the Naive Bayes model
nb_model = GaussianNB()
nb_model.fit(X_train, y_train)

# Step 6: Make predictions on the test data
y_pred = nb_model.predict(X_test)

# Step 7: Evaluate the model accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Naive Bayes Accuracy: {accuracy * 100:.2f}%")

# Step 8: Display classification report
print("Classification Report:\n", classification_report(y_test, y_pred))

# Step 9: Plotting the Confusion Matrix
conf_matrix = confusion_matrix(y_test, y_pred)
ConfusionMatrixDisplay(conf_matrix).plot()
plt.title("Confusion Matrix - Naive Bayes")
plt.show()