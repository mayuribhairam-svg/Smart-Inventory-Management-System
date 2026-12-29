import pandas as pd

# Dataset ka path
file_path = "Dataset/retail_store_inventory_project.csv"

# Dataset load karna
data = pd.read_csv(file_path)

# First 5 rows
print("========== First 5 Rows ==========")
print(data.head())

# Dataset Information
print("\n========== Dataset Information ==========")
data.info()

# Missing Values
print("\n========== Missing Values ==========")
print(data.isnull().sum())

# Dataset Shape
print("\n========== Dataset Shape ==========")
print(data.shape)

# Column Names
print("\n========== Column Names ==========")
print(data.columns)

# Dataset Information
print("\n========== Dataset Information ==========")
data.info()

# Missing Values
print("\n========== Missing Values ==========")
print(data.isnull().sum())

# Duplicate Values
print("\n========== Duplicate Rows ==========")
print(data.duplicated().sum())

# Statistical Summary
print("\n========== Dataset Summary ==========")
print(data.describe())

print("\nDataset Loaded Successfully")


print(f"\n")

# Remove Duplicate Rows
data = data.drop_duplicates()

# Check Missing Values Again
print("\nMissing Values After Cleaning")
print(data.isnull().sum())

print("\nData Cleaning Completed")

print(f"\n")
print(f"\n")

# Input Features
X = data[["Inventory Level", "Units Ordered", "Price"]]

# Output(Target)
y = data["Units Sold"]

print("\nFeatures Selected Successfully")

print("\nInput Features")
print(X.head())

print("\nTarget")
print(y.head())

