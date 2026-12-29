@echo off
cls
echo ================================================================
echo      SmartStock - Complete Setup and Data Import
echo ================================================================
echo.
echo This will:
echo   1. Setup database
echo   2. Create demo user and company
echo   3. Import all products from CSV
echo   4. Start the development server
echo.
echo Please wait...
echo.
pause
echo.

echo ================================================================
echo Step 1: Database Setup
echo ================================================================
python quick_setup.py

echo.
echo ================================================================
echo Step 2: Import Products from CSV
echo ================================================================
python import_csv_data.py

echo.
echo ================================================================
echo Setup Complete!
echo ================================================================
echo.
echo Starting development server...
echo Server will be available at: http://127.0.0.1:8000/
echo.
echo Login with:
echo   Email: demo@smartstock.com
echo   Password: demo123
echo.
echo Press Ctrl+C to stop the server
echo.
pause
echo.

python manage.py runserver
