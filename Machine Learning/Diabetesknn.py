# Step 1: Install scikit-learn (if needed, for Google Colab or Jupyter Notebook)
#pip install scikit-learn

# Step 2: Import necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Step 3: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 4: Split the data into features (X) and target (y)
X = df.drop('Outcome', axis=1)  # Features (everything except the 'Outcome' column)
y = df['Outcome']               # Target (the 'Outcome' column)

# Step 5: Standardize the features (scaling)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 6: Split the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 7: Create the KNN classifier (with k=5 neighbors as default)
knn_model = KNeighborsClassifier(n_neighbors=5)

# Step 8: Train the model on the training data
knn_model.fit(X_train, y_train)

# Step 9: Make predictions on the test data
y_pred = knn_model.predict(X_test)

# Step 10: Calculate the accuracy of the predictions
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")


# Loop over different k values to find the best one
for k in range(1, 21):
    knn_model = KNeighborsClassifier(n_neighbors=k)
    knn_model.fit(X_train, y_train)
    y_pred = knn_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"k={k}, Accuracy: {accuracy * 100:.2f}%")
