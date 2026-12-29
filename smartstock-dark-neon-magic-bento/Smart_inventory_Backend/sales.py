import pandas as pd
import os
from datetime import datetime

# ============================
# FILE PATH
# ============================

file_path = "Database/sales.csv"

# Create CSV if not exists
if not os.path.exists(file_path):
    df = pd.DataFrame(columns=["Sale_ID", "Product_ID", "Quantity_Sold", "Date"])
    df.to_csv(file_path, index=False)

data = pd.read_csv(file_path)

# ============================
# ADD SALE
# ============================

def add_sale():
    global data

    sale_id = "S" + str(len(data) + 1).zfill(3)
    print("\nGenerated Sale ID :", sale_id)

    product_id = input("Enter Product ID : ").strip()

    try:
        quantity = int(input("Enter Quantity Sold : "))

        if quantity <= 0:
            print("Invalid Quantity")
            return

    except ValueError:
        print("Please Enter Valid Number")
        return

    date = datetime.now().strftime("%d-%m-%Y")

    new_sale = {
        "Sale_ID": sale_id,
        "Product_ID": product_id,
        "Quantity_Sold": quantity,
        "Date": date
    }

    data.loc[len(data)] = new_sale
    data.to_csv(file_path, index=False)

    print("\nSale Added Successfully!")

# ============================
# VIEW SALES
# ============================

def view_sales():
    print("\n========== SALES RECORDS ==========\n")

    if data.empty:
        print("No Sales Available")
    else:
        print(data)

# ============================
# SALES SUMMARY
# ============================

def sales_summary():
    if data.empty:
        print("\nNo Sales Data Available")
        return

    print("\n========== SALES SUMMARY ==========")
    print("Total Sales Records :", len(data))
    print("Total Units Sold :", data["Quantity_Sold"].sum())
    print("Average Quantity Sold :", round(data["Quantity_Sold"].mean(), 2))
    print("Highest Quantity Sold :", data["Quantity_Sold"].max())
    print("Lowest Quantity Sold :", data["Quantity_Sold"].min())

# ============================
# MENU
# ============================

while True:

    print("\n========== SALES MENU ==========")
    print("1. Add Sale")
    print("2. View Sales")
    print("3. Sales Summary")
    print("4. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_sale()
        data = pd.read_csv(file_path)

    elif choice == "2":
        view_sales()

    elif choice == "3":
        sales_summary()

    elif choice == "4":
        print("\nReturning to Main Menu...")
        break

    else:
        print("Invalid Choice")


