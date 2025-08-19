# Step 1: Import necessary libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, f1_score, roc_auc_score
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 3: Data Preprocessing
# Features and target
X = df.drop('Outcome', axis=1)  # Features
y = df['Outcome']               # Target (Outcome)

# Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 5: Define models
models = {
    "Linear Regression": LinearRegression(),
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(),
    "SVM": SVC(probability=True),
    "Naive Bayes": GaussianNB(),
    "KNN": KNeighborsClassifier(),
    "K-Means": KMeans(n_clusters=2, random_state=42),
    "Random Forest": RandomForestClassifier(),
    "Gradient Boosting": GradientBoostingClassifier(),
    "AdaBoosting": AdaBoostClassifier()
}

# Store results
results = {}

# Step 6: Apply PCA (Dimensionality Reduction) for visualization later
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Step 7: Train models and collect metrics
for model_name, model in models.items():
    if model_name == "K-Means":
        model.fit(X_train)
        y_pred = model.predict(X_test)
        # Adjust cluster labeling to match actual labels
        y_pred = np.where(y_pred == 0, 1, 0)  # Assuming cluster 0 corresponds to diabetes
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_pred)
        results[model_name] = {"Accuracy": accuracy, "F1 Score": f1, "ROC-AUC": roc_auc}
    elif model_name == "Linear Regression":
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test).round()
        accuracy = accuracy_score(y_test, y_pred)
        results[model_name] = {"Accuracy": accuracy}  # Using accuracy for comparison purposes
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else y_pred)
        results[model_name] = {"Accuracy": accuracy, "F1 Score": f1, "ROC-AUC": roc_auc}

# Step 8: Display the results
results_df = pd.DataFrame(results).T
print(results_df)

# Step 9: Confusion matrix visualization for Logistic Regression as example
model = models["Logistic Regression"]
y_pred = model.predict(X_test)
conf_matrix = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,4))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['No Diabetes', 'Diabetes'], yticklabels=['No Diabetes', 'Diabetes'])
plt.title('Confusion Matrix for Logistic Regression')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.show()

# Step 10: Plot the comparison of model accuracy
results_df['Accuracy'].plot(kind='bar', color='skyblue')
plt.title('Model Comparison - Accuracy')
plt.ylabel('Accuracy')
plt.xticks(rotation=45)
plt.show()

# Step 11: PCA Visualization of Clusters (K-Means example)
plt.figure(figsize=(8, 6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='coolwarm', s=50)
plt.title('PCA Visualization of Data')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.show()
