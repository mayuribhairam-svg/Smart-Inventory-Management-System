@echo off
cls
echo ================================================================
echo           Importing Products from CSV Dataset
echo ================================================================
echo.
echo This will import all products from retail_store_inventory_project.csv
echo.
echo Please wait...
echo.

python import_csv_data.py

echo.
echo ================================================================
echo Import complete! Start the server to view products.
echo ================================================================
echo.
pause
