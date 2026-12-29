import pandas as pd
import os


# ============================================================
# SMART INVENTORY FORECASTING SYSTEM
# PROFESSIONAL DASHBOARD
# ============================================================


PRODUCT_FILE = "Database/products.csv"
FORECAST_FILE = "Database/forecast.csv"


# ============================================================
# LOAD PRODUCTS
# ============================================================

if not os.path.exists(PRODUCT_FILE):
    raise FileNotFoundError(
        "Database/products.csv not found!"
    )


products = pd.read_csv(PRODUCT_FILE)


# ============================================================
# BASIC CALCULATIONS
# ============================================================

total_products = len(products)

total_stock = products["Quantity"].sum()

inventory_value = (
    products["Quantity"] * products["Price"]
).sum()


# Low stock threshold
LOW_STOCK_LIMIT = 10


low_stock_products = products[
    products["Quantity"] <= LOW_STOCK_LIMIT
]


low_stock_count = len(low_stock_products)


# ============================================================
# STOCK STATUS
# ============================================================

def get_stock_status(quantity):

    if quantity <= 5:
        return "Critical"

    elif quantity <= 10:
        return "Low"

    elif quantity <= 20:
        return "Moderate"

    else:
        return "Healthy"


products["Stock_Status"] = products[
    "Quantity"
].apply(get_stock_status)


# ============================================================
# RECOMMENDATION
# ============================================================

def get_recommendation(quantity):

    if quantity <= 5:
        return "URGENT: Reorder immediately"

    elif quantity <= 10:
        return "Reorder soon"

    elif quantity <= 20:
        return "Monitor stock"

    else:
        return "Stock level is healthy"


products["Recommendation"] = products[
    "Quantity"
].apply(get_recommendation)


# ============================================================
# DASHBOARD SUMMARY
# ============================================================

print("\n")
print("=" * 55)
print("        SMART INVENTORY DASHBOARD")
print("=" * 55)

print(f"Total Products       : {total_products}")
print(f"Total Stock          : {total_stock}")
print(f"Inventory Value      : ₹{inventory_value:,.2f}")
print(f"Low Stock Products   : {low_stock_count}")

print("=" * 55)


# ============================================================
# LOW STOCK ALERT
# ============================================================

print("\nLOW STOCK ALERT")
print("-" * 55)


if low_stock_count == 0:

    print("✓ No low stock products.")

else:

    for _, product in low_stock_products.iterrows():

        print(
            f"⚠ {product['Product_Name']} "
            f"| Stock: {product['Quantity']} "
            f"| {get_recommendation(product['Quantity'])}"
        )


# ============================================================
# PRODUCT STATUS
# ============================================================

print("\nPRODUCT STOCK STATUS")
print("-" * 55)


for _, product in products.iterrows():

    print(
        f"{product['Product_Name']:<15}"
        f" Stock: {product['Quantity']:<5}"
        f" Status: {product['Stock_Status']:<10}"
        f" → {product['Recommendation']}"
    )


# ============================================================
# FORECAST INFORMATION
# ============================================================

print("\nAI FORECAST")
print("-" * 55)


if os.path.exists(FORECAST_FILE):

    forecast = pd.read_csv(
        FORECAST_FILE
    )

    if "Predicted_Quantity" in forecast.columns:

        average_prediction = forecast[
            "Predicted_Quantity"
        ].mean()

        print(
            f"Average Predicted Demand : "
            f"{average_prediction:.2f}"
        )

        print(
            "✓ AI demand forecast available."
        )

    else:

        print(
            "Forecast column not available."
        )

else:

    print(
        "Forecast data not available yet."
    )


# ============================================================
# FUNCTION FOR OTHER FILES
# ============================================================

def get_dashboard_data():

    return {

        "total_products":
            int(total_products),

        "total_stock":
            int(total_stock),

        "inventory_value":
            float(inventory_value),

        "low_stock_count":
            int(low_stock_count),

        "low_stock_products":
            low_stock_products[
                [
                    "Product_ID",
                    "Product_Name",
                    "Quantity",
                    "Price",
                    "Stock_Status",
                    "Recommendation"
                ]
            ].to_dict(
                orient="records"
            ),

        "products":
            products.to_dict(
                orient="records"
            )
    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print("\nDashboard loaded successfully!")