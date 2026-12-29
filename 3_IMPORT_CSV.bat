@echo off
echo Importing CSV data...
cd /d "d:\Smart Inventory Django"
python import_csv_data.py
echo CSV import complete!
pause
