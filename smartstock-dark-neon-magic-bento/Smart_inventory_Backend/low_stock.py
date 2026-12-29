import pandas as pd

file_path = "Database/products.csv"

data = pd.read_csv(file_path)

print("\n========== LOW STOCK ALERT ==========\n")

low_stock_found = False

for index, row in data.iterrows():

    if row["Quantity"] <= 10:

        low_stock_found = True

        print("-----------------------------------")
        print("⚠ LOW STOCK ALERT")
        print("Product ID   :", row["Product_ID"])
        print("Product Name :", row["Product_Name"])
        print("Category     :", row["Category"])
        print("Quantity     :", row["Quantity"])
        print("Price        :", row["Price"])
        print("-----------------------------------")

if not low_stock_found:
    print("✅ No low stock products found.")