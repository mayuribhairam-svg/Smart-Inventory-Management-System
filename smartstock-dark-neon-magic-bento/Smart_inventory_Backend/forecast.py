import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


# ============================
# CHECK DATASET FILE
# ============================

dataset_path = "Dataset/retail_store_inventory_project.csv"

if not os.path.exists(dataset_path):
    print("Dataset file not found!")
    exit()

# ============================
# LOAD DATASET
# ============================

data = pd.read_csv(dataset_path)

# ============================
# INPUT FEATURES
# ============================

X = data[["Inventory Level", "Units Ordered", "Price"]]

# ============================
# TARGET
# ============================

y = data["Units Sold"]

# ============================
# SPLIT DATA
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ============================
# CREATE MODEL
# ============================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# ============================
# TRAIN MODEL
# ============================

model.fit(X_train, y_train)

# ============================
# PREDICTION
# ============================

prediction = model.predict(X_test)

# ============================
# ACCURACY
# ============================

mae = mean_absolute_error(y_test, prediction)
r2 = r2_score(y_test, prediction)

print("\n========== MODEL PERFORMANCE ==========")
print("Mean Absolute Error :", round(mae, 2))
print("R2 Score            :", round(r2, 2))

# ============================
# FIRST 10 PREDICTIONS
# ============================

result = pd.DataFrame({
    "Actual Units Sold": y_test.values,
    "Predicted Units Sold": prediction.round(2)
})

print("\n========== FIRST 10 PREDICTIONS ==========")
print(result.head(10))

# ============================
# SAVE FORECAST
# ============================

forecast_data = pd.DataFrame({
    "Forecast_ID": range(1, len(prediction) + 1),
    "Product_ID": data.iloc[X_test.index]["Product ID"].values,
    "Predicted_Quantity": prediction.round().astype(int)
})

os.makedirs("Database", exist_ok=True)

forecast_data = forecast_data.head(20)
forecast_data.to_csv("Database/forecast.csv", index=False)

print("\nForecast saved successfully in Database/forecast.csv")

# ============================
# FORECAST SUMMARY
# ============================

print("\n========== FORECAST SUMMARY ==========")
print("Total Predictions          :", len(prediction))
print("Average Predicted Quantity :", round(prediction.mean(), 2))
print("Maximum Predicted Quantity :", int(prediction.max()))
print("Minimum Predicted Quantity :", int(prediction.min()))