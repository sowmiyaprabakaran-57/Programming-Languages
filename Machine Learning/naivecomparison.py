import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the Dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 2: Create a line plot
plt.figure(figsize=(12, 6))

# Plotting glucose levels
plt.plot(df.index, df['Glucose'], label='Glucose Levels', color='blue', marker='o', linestyle='-', alpha=0.7)

# Plotting blood pressure levels
plt.plot(df.index, df['BloodPressure'], label='Blood Pressure Levels', color='orange', marker='o', linestyle='-', alpha=0.7)

# Adding titles and labels
plt.title('Glucose and Blood Pressure Levels', fontsize=16)
plt.xlabel('Index (Data Points)', fontsize=14)
plt.ylabel('Levels', fontsize=14)
plt.legend()
plt.grid(True)

# Set limits for y-axis for better visualization
plt.ylim(0, df[['Glucose', 'BloodPressure']].max().max() + 10)

# Show the plot
plt.show()
