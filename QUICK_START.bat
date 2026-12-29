@echo off
color 0B
title Smart Inventory System - Quick Start
echo.
echo ================================================================================
echo                    SMART INVENTORY SYSTEM - QUICK START
echo ================================================================================
echo.
echo Starting setup process...
echo.

cd /d "d:\Smart Inventory Django"

echo [Step 1/4] Creating database tables...
echo ----------------------------------------
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo.
    echo ERROR: Database setup failed!
    pause
    exit /b 1
)
echo SUCCESS: Database ready!
echo.

echo [Step 2/4] Creating demo user and company...
echo ----------------------------------------
python quick_setup.py
if errorlevel 1 (
    echo.
    echo ERROR: User setup failed!
    pause
    exit /b 1
)
echo SUCCESS: Demo user created!
echo.

echo [Step 3/4] Importing products from CSV...
echo ----------------------------------------
python import_csv_data.py
if errorlevel 1 (
    echo.
    echo WARNING: CSV import failed (non-critical)
)
echo Products imported!
echo.

echo ================================================================================
echo                            SETUP COMPLETE!
echo ================================================================================ 
echo.
echo Login Information:
echo   URL: http://127.0.0.1:8000/
echo   Email: demo@smartstock.com
echo   Password: demo123
echo.
echo Features Available:
echo   - Animated Dashboard with colored cards
echo   - Product Management (with category support)
echo   - Sales Tracking
echo   - Purchase Management
echo   - Inventory Intelligence
echo   - Forecasting
echo   - AI Assistant
echo   - Reports (4 types)
echo.
echo [Step 4/4] Starting development server...
echo ----------------------------------------
echo.
echo Server starting at: http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver
