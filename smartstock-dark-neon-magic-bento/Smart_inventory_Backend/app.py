import os
import pandas as pd
from flask import Flask
app = Flask(__name__)


# ============================
# DASHBOARD
# ============================

try:
    products = pd.read_csv("Database/products.csv")

    total_products = len(products)
    total_stock = products["Quantity"].sum()
    inventory_value = (products["Quantity"] * products["Price"]).sum()
    low_stock = len(products[products["Quantity"] <= 10])

    print("\n========== DASHBOARD ==========")
    print("📦 Total Products      :", total_products)
    print("📊 Total Stock         :", total_stock)
    print("💰 Inventory Value     : ₹", inventory_value)
    print("⚠ Low Stock Products  :", low_stock)
    print("=" * 35)

except FileNotFoundError:
    print("products.csv file not found.")

# ============================
# MAIN MENU
# ============================

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Inventory")
    print("2. Sales")
    print("3. Forecast")
    print("4. Reports")
    print("5. About Project")
    print("6. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        os.system("python inventory.py")

    elif choice == "2":
        os.system("python sales.py")

    elif choice == "3":
        os.system("python forecast.py")

    elif choice == "4":
        os.system("python reports.py")

    elif choice == "5":
        print("\n========== ABOUT PROJECT ==========")
        print("Project Name : Smart Inventory Forecasting System")
        print("Language     : Python")
        print("Algorithm    : Random Forest")
        print("Database     : CSV")
        print("Developer    : Mayuri Bhairam")
        input("\nPress Enter to Continue...")

    elif choice == "6":
        print("\nThank You For Using")
        print("Smart Inventory Forecasting System")
        print("Have a Nice Day 😊")
        break

    else: 
        print("Invalid Choice")