import pandas as pd
import matplotlib.pyplot as plt
import os


# ============================================================
# SMART INVENTORY FORECASTING SYSTEM
# PROFESSIONAL CHARTS
# ============================================================


# ============================================================
# SETTINGS
# ============================================================

PRODUCT_FILE = "Database/products.csv"
SALES_FILE = "Database/sales.csv"
FORECAST_FILE = "Database/forecast.csv"

OUTPUT_FOLDER = "Charts_Output"

# Create output folder automatically
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# ============================================================
# LOAD DATA
# ============================================================

print("\n==============================================")
print("   SMART INVENTORY FORECASTING SYSTEM")
print("==============================================")

print("\nLoading data...")

products = pd.read_csv(PRODUCT_FILE)
sales = pd.read_csv(SALES_FILE)


# ============================================================
# CHECK REQUIRED COLUMNS
# ============================================================

product_columns = [
    "Product_ID",
    "Product_Name",
    "Category",
    "Quantity",
    "Price"
]

sales_columns = [
    "Sale_ID",
    "Product_ID",
    "Quantity_Sold",
    "Date"
]

for column in product_columns:
    if column not in products.columns:
        raise ValueError(
            f"Missing column '{column}' in products.csv"
        )

for column in sales_columns:
    if column not in sales.columns:
        raise ValueError(
            f"Missing column '{column}' in sales.csv"
        )


print("Data loaded successfully!")


# ============================================================
# GRAPH 1
# CURRENT INVENTORY STOCK
# ============================================================

print("\nCreating Graph 1: Current Inventory Stock...")

stock = (
    products
    .groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.bar(
    stock.index,
    stock.values,
    color="#2563EB",
    edgecolor="white",
    linewidth=1.5
)

# Add values on bars
for bar in bars:

    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        str(int(height)),
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold",
        color="#1F2937"
    )


ax.set_title(
    "Current Inventory Stock",
    fontsize=20,
    fontweight="bold",
    color="#111827",
    pad=20
)

ax.set_xlabel(
    "Product",
    fontsize=12,
    fontweight="bold"
)

ax.set_ylabel(
    "Available Quantity",
    fontsize=12,
    fontweight="bold"
)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_FOLDER}/current_inventory_stock.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

plt.close()


# ============================================================
# GRAPH 2
# SALES TREND
# ============================================================

print("Creating Graph 2: Sales Trend...")

sales["Date"] = pd.to_datetime(
    sales["Date"],
    errors="coerce"
)

sales = sales.dropna(subset=["Date"])

daily_sales = (
    sales
    .groupby("Date")["Quantity_Sold"]
    .sum()
    .sort_index()
)

fig, ax = plt.subplots(figsize=(11, 6))

ax.plot(
    daily_sales.index,
    daily_sales.values,
    color="#10B981",
    linewidth=3,
    marker="o",
    markersize=7,
    markerfacecolor="white",
    markeredgewidth=2
)

ax.fill_between(
    daily_sales.index,
    daily_sales.values,
    color="#10B981",
    alpha=0.10
)

ax.set_title(
    "Sales Trend",
    fontsize=20,
    fontweight="bold",
    color="#111827",
    pad=20
)

ax.set_xlabel(
    "Date",
    fontsize=12,
    fontweight="bold"
)

ax.set_ylabel(
    "Quantity Sold",
    fontsize=12,
    fontweight="bold"
)

ax.grid(
    linestyle="--",
    alpha=0.25
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.xticks(rotation=35, ha="right")

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_FOLDER}/sales_trend.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

plt.close()


# ============================================================
# GRAPH 3
# PRODUCT-WISE SALES
# ============================================================

print("Creating Graph 3: Product-wise Sales...")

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

product_sales = product_sales.sort_values(
    "Quantity_Sold",
    ascending=False
)

fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.bar(
    product_sales["Product_Name"],
    product_sales["Quantity_Sold"],
    color="#F59E0B",
    edgecolor="white",
    linewidth=1.5
)

for bar in bars:

    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        str(int(height)),
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )


ax.set_title(
    "Product-wise Sales Performance",
    fontsize=20,
    fontweight="bold",
    color="#111827",
    pad=20
)

ax.set_xlabel(
    "Product",
    fontsize=12,
    fontweight="bold"
)

ax.set_ylabel(
    "Total Quantity Sold",
    fontsize=12,
    fontweight="bold"
)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_FOLDER}/product_wise_sales.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

plt.close()


# ============================================================
# GRAPH 4
# PROFESSIONAL INVENTORY DONUT CHART
# ============================================================

print("Creating Graph 4: Inventory Distribution...")


product_stock = (
    products
    .groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

total_stock = product_stock.sum()


# Professional color palette

colors = [
    "#2563EB",
    "#7C3AED",
    "#06B6D4",
    "#10B981",
    "#F59E0B",
    "#EF4444",
    "#EC4899",
    "#14B8A6"
]

# Repeat colors if products are more than colors
while len(colors) < len(product_stock):

    colors = colors + colors

colors = colors[:len(product_stock)]


fig, ax = plt.subplots(
    figsize=(11, 9)
)


# Donut Chart

wedges, texts, autotexts = ax.pie(

    product_stock.values,

    labels=product_stock.index,

    autopct="%1.1f%%",

    startangle=90,

    colors=colors,

    explode=[
        0.025
        for _ in product_stock
    ],

    pctdistance=0.78,

    wedgeprops={
        "width": 0.42,
        "edgecolor": "white",
        "linewidth": 3
    },

    textprops={
        "fontsize": 11,
        "fontweight": "bold",
        "color": "#374151"
    }
)


# Percentage text

for autotext in autotexts:

    autotext.set_color("white")

    autotext.set_fontsize(10)

    autotext.set_fontweight("bold")


# Center text

ax.text(
    0,
    0.08,
    "TOTAL",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold",
    color="#6B7280"
)

ax.text(
    0,
    -0.12,
    f"{int(total_stock)}",
    ha="center",
    va="center",
    fontsize=28,
    fontweight="bold",
    color="#2563EB"
)

ax.text(
    0,
    -0.30,
    "UNITS",
    ha="center",
    va="center",
    fontsize=10,
    fontweight="bold",
    color="#9CA3AF"
)


# Title

ax.set_title(
    "Inventory Distribution by Product",
    fontsize=21,
    fontweight="bold",
    color="#111827",
    pad=30
)


# Subtitle

fig.text(
    0.5,
    0.91,
    "Percentage contribution of each product to total inventory",
    ha="center",
    fontsize=11,
    color="#6B7280"
)


ax.set_aspect("equal")


plt.tight_layout()


plt.savefig(
    f"{OUTPUT_FOLDER}/inventory_distribution.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

plt.close()


# ============================================================
# GRAPH 5
# ACTUAL VS PREDICTED DEMAND
# ============================================================

print("Creating Graph 5: Actual vs Predicted Demand...")


if os.path.exists(FORECAST_FILE):

    forecast = pd.read_csv(
        FORECAST_FILE
    )


    # Check forecast columns

    if (
        "Product_ID" in forecast.columns
        and
        "Predicted_Quantity" in forecast.columns
    ):

        # Add product names

        forecast = forecast.merge(
            products[
                ["Product_ID", "Product_Name"]
            ],
            on="Product_ID",
            how="left"
        )


        # Calculate actual sales

        actual_sales = (
            sales
            .groupby("Product_ID")[
                "Quantity_Sold"
            ]
            .sum()
        )


        forecast[
            "Actual_Quantity"
        ] = forecast[
            "Product_ID"
        ].map(
            actual_sales
        )


        forecast[
            "Actual_Quantity"
        ] = forecast[
            "Actual_Quantity"
        ].fillna(0)


        # Remove duplicate products

        forecast = forecast.drop_duplicates(
            subset=["Product_ID"]
        )


        # Create chart

        x = range(len(forecast))

        width = 0.35

        fig, ax = plt.subplots(
            figsize=(11, 6)
        )


        actual_bars = ax.bar(
            [
                i - width / 2
                for i in x
            ],

            forecast[
                "Actual_Quantity"
            ],

            width=width,

            label="Actual Demand",

            color="#2563EB"
        )


        predicted_bars = ax.bar(
            [
                i + width / 2
                for i in x
            ],

            forecast[
                "Predicted_Quantity"
            ],

            width=width,

            label="Predicted Demand",

            color="#EF4444"
        )


        # Values above bars

        for bar in actual_bars:

            height = bar.get_height()

            ax.text(
                bar.get_x()
                + bar.get_width() / 2,

                height + 0.5,

                str(round(height)),

                ha="center",

                va="bottom",

                fontsize=9
            )


        for bar in predicted_bars:

            height = bar.get_height()

            ax.text(
                bar.get_x()
                + bar.get_width() / 2,

                height + 0.5,

                str(round(height)),

                ha="center",

                va="bottom",

                fontsize=9
            )


        ax.set_title(
            "Actual vs Predicted Demand",
            fontsize=20,
            fontweight="bold",
            color="#111827",
            pad=20
        )


        ax.set_xlabel(
            "Product",
            fontsize=12,
            fontweight="bold"
        )


        ax.set_ylabel(
            "Quantity",
            fontsize=12,
            fontweight="bold"
        )


        ax.set_xticks(
            list(x)
        )


        ax.set_xticklabels(
            forecast[
                "Product_Name"
            ],
            rotation=30,
            ha="right"
        )


        ax.legend(
            frameon=False
        )


        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.25
        )


        ax.spines[
            "top"
        ].set_visible(False)

        ax.spines[
            "right"
        ].set_visible(False)


        plt.tight_layout()


        plt.savefig(
            f"{OUTPUT_FOLDER}/actual_vs_predicted.png",
            dpi=300,
            bbox_inches="tight",
            facecolor="white"
        )


        plt.show()

        plt.close()


    else:

        print(
            "forecast.csv does not contain required columns."
        )

else:

    print(
        "forecast.csv not found. Graph 5 skipped."
    )


# ============================================================
# FINAL MESSAGE
# ============================================================

print("\n==============================================")
print("       ALL CHARTS GENERATED SUCCESSFULLY")
print("==============================================")

print("\nCharts saved inside:")

print(
    f"{OUTPUT_FOLDER}/"
)

print("\nGenerated charts:")

print("1. Current Inventory Stock")
print("2. Sales Trend")
print("3. Product-wise Sales")
print("4. Inventory Distribution")
print("5. Actual vs Predicted Demand")

print("\n==============================================")