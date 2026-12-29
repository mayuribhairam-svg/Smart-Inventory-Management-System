import pandas as pd
import os

# CSV Read Function
def read_csv(file_path):
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    else:
        return pd.DataFrame()

# CSV Save Function
def save_csv(data, file_path):
    data.to_csv(file_path, index=False)
    print("File Saved Successfully")

# Test
products = read_csv("Database/products.csv")
print(products)

save_csv(products, "Database/products.csv")