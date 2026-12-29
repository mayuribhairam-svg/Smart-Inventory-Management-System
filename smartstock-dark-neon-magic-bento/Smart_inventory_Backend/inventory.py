import os
import pandas as pd

# ============================
# CHECK CSV FILE
# ============================

file_path = "Database/products.csv"

if not os.path.exists(file_path):
    print("Products.csv File Not Found")
    exit()

# Load Data
data = pd.read_csv(file_path)

# ============================
# ADD PRODUCT
# ============================

def add_product():
    global data

    product_id = "P" + str(len(data) + 1).zfill(3)

    print("Generated Product ID :", product_id) 

    # Duplicate Product ID Check
    if product_id in data["Product_ID"].astype(str).values:
        print("Product ID Already Exists")
        return

    product_name = input("Enter Product Name : ")

    category = input("Enter Category : ")

    quantity = int(input("Enter Quantity : "))

    # Quantity Validation
    if quantity < 0:
        print("Quantity cannot be negative")
        return

    price = float(input("Enter Price : "))

    # Price Validation
    if price <= 0:
        print("Invalid Price")
        return

    new_product = {
        "Product_ID": product_id,
        "Product_Name": product_name,
        "Category": category,
        "Quantity": quantity,
        "Price": price
    }

    data.loc[len(data)] = new_product

    data.to_csv(file_path, index=False)

    print("\nProduct Added Successfully")

# ============================
# SEARCH PRODUCT
# ============================

def search_product():

    product_name = input("Enter Product Name : ")

    result = data[
        data["Product_Name"].str.lower() == product_name.lower()
    ]

    if result.empty:
        print("Product Not Found")
        print("\nAvailable Products:")
        for name in data["Product_Name"]:
            print("-", name)
    else:
        print("\nProduct Found\n")
        print(result)

# ============================
# LOW STOCK REPORT
# ============================

def low_stock():

    print("\n========== LOW STOCK REPORT ==========\n")

    low_stock_products = data[data["Quantity"] < 10]

    if low_stock_products.empty:
        print("No Low Stock Products")

    else:
        print(low_stock_products)

# ============================
# INVENTORY MENU
# ============================

while True:

    print("\n========== INVENTORY MENU ==========")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Low Stock Report")
    print("4. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_product()

    elif choice == "2":
        search_product()

    elif choice == "3":
        low_stock()

    elif choice == "4":
        print("\nReturning to Main Menu...")
        break

    else:
        print("Invalid Choice")