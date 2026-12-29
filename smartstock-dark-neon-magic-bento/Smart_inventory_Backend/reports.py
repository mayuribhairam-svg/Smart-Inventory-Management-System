import pandas as pd
import os
from datetime import datetime


# ============================================================
# SMART INVENTORY FORECASTING SYSTEM
# PROFESSIONAL INVENTORY REPORT
# ============================================================

PRODUCT_FILE = "Database/products.csv"
SALES_FILE = "Database/sales.csv"
FORECAST_FILE = "Database/forecast.csv"

REPORT_FOLDER = "Reports"

# Create Reports folder
os.makedirs(REPORT_FOLDER, exist_ok=True)


# ============================================================
# LOAD DATA
# ============================================================

if not os.path.exists(PRODUCT_FILE):
    raise FileNotFoundError("products.csv not found!")

if not os.path.exists(SALES_FILE):
    raise FileNotFoundError("sales.csv not found!")


products = pd.read_csv(PRODUCT_FILE)
sales = pd.read_csv(SALES_FILE)


# Remove accidental spaces from column names
products.columns = products.columns.str.strip()
sales.columns = sales.columns.str.strip()


# ============================================================
# CHECK REQUIRED COLUMNS
# ============================================================

required_product_columns = [
    "Product_ID",
    "Product_Name",
    "Category",
    "Quantity",
    "Price"
]

required_sales_columns = [
    "Sale_ID",
    "Product_ID",
    "Quantity_Sold",
    "Date"
]


for column in required_product_columns:

    if column not in products.columns:

        raise ValueError(
            f"Missing column '{column}' in products.csv"
        )


for column in required_sales_columns:

    if column not in sales.columns:

        raise ValueError(
            f"Missing column '{column}' in sales.csv"
        )


# ============================================================
# STOCK STATUS
# ============================================================

def get_stock_status(quantity):

    if quantity <= 5:
        return "CRITICAL"

    elif quantity <= 10:
        return "LOW"

    elif quantity <= 20:
        return "MODERATE"

    else:
        return "HEALTHY"


def get_recommendation(quantity):

    if quantity <= 5:
        return "URGENT REORDER"

    elif quantity <= 10:
        return "REORDER SOON"

    elif quantity <= 20:
        return "MONITOR STOCK"

    else:
        return "STOCK HEALTHY"


# IMPORTANT:
# Create columns BEFORE using them anywhere

products["Stock_Status"] = products["Quantity"].apply(
    get_stock_status
)

products["Recommendation"] = products["Quantity"].apply(
    get_recommendation
)


# ============================================================
# BASIC CALCULATIONS
# ============================================================

total_products = len(products)

total_stock = int(products["Quantity"].sum())

inventory_value = (
    products["Quantity"] * products["Price"]
).sum()

total_sales = int(
    sales["Quantity_Sold"].sum()
)


# ============================================================
# STOCK CATEGORIES
# ============================================================

low_stock = products[
    products["Quantity"] <= 10
].copy()

critical_stock = products[
    products["Quantity"] <= 5
].copy()


# ============================================================
# TOP SELLING PRODUCT
# ============================================================

product_sales = (
    sales
    .groupby("Product_ID")["Quantity_Sold"]
    .sum()
    .reset_index()
)


product_sales = product_sales.merge(
    products[
        ["Product_ID", "Product_Name"]
    ],
    on="Product_ID",
    how="left"
)


if not product_sales.empty:

    top_product = product_sales.loc[
        product_sales["Quantity_Sold"].idxmax()
    ]

    top_product_name = top_product["Product_Name"]

    top_product_quantity = int(
        top_product["Quantity_Sold"]
    )

else:

    top_product_name = "No sales data"

    top_product_quantity = 0


# ============================================================
# HIGHEST STOCK
# ============================================================

highest_stock = products.loc[
    products["Quantity"].idxmax()
]

highest_stock_name = highest_stock["Product_Name"]

highest_stock_quantity = int(
    highest_stock["Quantity"]
)


# ============================================================
# LOWEST STOCK
# ============================================================

lowest_stock = products.loc[
    products["Quantity"].idxmin()
]

lowest_stock_name = lowest_stock["Product_Name"]

lowest_stock_quantity = int(
    lowest_stock["Quantity"]
)


# ============================================================
# FORECAST
# ============================================================

average_prediction = 0

if os.path.exists(FORECAST_FILE):

    forecast = pd.read_csv(FORECAST_FILE)

    forecast.columns = forecast.columns.str.strip()

    if "Predicted_Quantity" in forecast.columns:

        average_prediction = float(
            forecast["Predicted_Quantity"].mean()
        )


# ============================================================
# PROFESSIONAL REPORT
# ============================================================

print("\n")

print("=" * 72)

print(
    "             SMART INVENTORY FORECASTING SYSTEM"
)

print(
    "                  PROFESSIONAL REPORT"
)

print("=" * 72)


print(
    "Report Generated :",
    datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )
)

print("=" * 72)


# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

print("\n📊 EXECUTIVE SUMMARY")

print("-" * 72)

print(
    f"Total Products          : {total_products}"
)

print(
    f"Total Inventory Stock   : {total_stock} units"
)

print(
    f"Inventory Value         : ₹{inventory_value:,.2f}"
)

print(
    f"Total Quantity Sold     : {total_sales} units"
)

print(
    f"Low Stock Products      : {len(low_stock)}"
)

print(
    f"Critical Stock Products : {len(critical_stock)}"
)


# ============================================================
# INVENTORY PERFORMANCE
# ============================================================

print("\n📦 INVENTORY PERFORMANCE")

print("-" * 72)

print(
    f"Highest Stock Product : "
    f"{highest_stock_name} "
    f"({highest_stock_quantity} units)"
)

print(
    f"Lowest Stock Product  : "
    f"{lowest_stock_name} "
    f"({lowest_stock_quantity} units)"
)

print(
    f"Top Selling Product   : "
    f"{top_product_name} "
    f"({top_product_quantity} units sold)"
)


# ============================================================
# LOW STOCK ALERT
# ============================================================

print("\n🚨 LOW STOCK ALERT")

print("-" * 72)


if low_stock.empty:

    print(
        "✓ All products have sufficient stock."
    )

else:

    for _, product in low_stock.iterrows():

        print(
            f"⚠ {product['Product_Name']:<18}"
            f" Stock: {int(product['Quantity']):<5}"
            f" Status: {product['Stock_Status']:<10}"
            f" Action: {product['Recommendation']}"
        )


# ============================================================
# PRODUCT DETAILS
# ============================================================

print("\n📋 PRODUCT INVENTORY DETAILS")

print("-" * 72)

print(
    f"{'Product':<18}"
    f"{'Stock':<10}"
    f"{'Price':<15}"
    f"{'Status':<12}"
    f"Recommendation"
)

print("-" * 72)


for _, product in products.iterrows():

    print(
        f"{str(product['Product_Name']):<18}"
        f"{int(product['Quantity']):<10}"
        f"₹{float(product['Price']):<13,.0f}"
        f"{product['Stock_Status']:<12}"
        f"{product['Recommendation']}"
    )


# ============================================================
# AI FORECAST
# ============================================================

print("\n🔮 AI DEMAND FORECAST")

print("-" * 72)


if average_prediction > 0:

    print(
        f"Average Predicted Demand : "
        f"{average_prediction:.2f} units"
    )

    if average_prediction > total_stock:

        print(
            "⚠ Forecast Warning:"
        )

        print(
            "Predicted demand is higher "
            "than current total stock."
        )

    else:

        print(
            "✓ Current stock appears sufficient "
            "for average predicted demand."
        )

else:

    print(
        "Forecast data is not available."
    )


# ============================================================
# SMART RECOMMENDATIONS
# ============================================================

print("\n💡 SMART RECOMMENDATIONS")

print("-" * 72)


if not critical_stock.empty:

    print(
        "🔴 URGENT:"
    )

    for _, product in critical_stock.iterrows():

        print(
            f"   → Reorder {product['Product_Name']} "
            f"immediately."
        )


if len(low_stock) > len(critical_stock):

    print(
        "🟡 WARNING:"
    )

    print(
        "   → Some products have low inventory."
    )

    print(
        "   → Monitor stock and reorder soon."
    )


if low_stock.empty:

    print(
        "🟢 HEALTHY:"
    )

    print(
        "   → Inventory levels are currently healthy."
    )


# ============================================================
# SAVE REPORT FILES
# ============================================================

inventory_report = (
    f"{REPORT_FOLDER}/inventory_report.csv"
)

low_stock_report = (
    f"{REPORT_FOLDER}/low_stock_report.csv"
)

sales_report = (
    f"{REPORT_FOLDER}/sales_report.csv"
)


products.to_csv(
    inventory_report,
    index=False
)


low_stock.to_csv(
    low_stock_report,
    index=False
)


product_sales.to_csv(
    sales_report,
    index=False
)


# ============================================================
# FINAL MESSAGE
# ============================================================

print("\n")

print("=" * 72)

print(
    "             ✅ REPORT GENERATED SUCCESSFULLY"
)

print("=" * 72)

print(
    f"📄 Inventory Report : {inventory_report}"
)

print(
    f"🚨 Low Stock Report : {low_stock_report}"
)

print(
    f"📊 Sales Report     : {sales_report}"
)

print("=" * 72)

print(
    "\nYour Smart Inventory Report is ready! 🚀"
)