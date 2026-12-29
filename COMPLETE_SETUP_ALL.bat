@echo off
color 0A
echo ================================================================================
echo   SMART INVENTORY SYSTEM - AUTOMATED SETUP
echo ================================================================================
echo.

cd /d "d:\Smart Inventory Django"

echo [1/4] Running migrations...
echo ----------------------------------------
python manage.py makemigrations
if errorlevel 1 (
    echo ERROR: Migrations failed!
    pause
    exit /b 1
)

python manage.py migrate
if errorlevel 1 (
    echo ERROR: Migration apply failed!
    pause
    exit /b 1
)
echo SUCCESS: Database tables created!
echo.

echo [2/4] Creating demo user and company...
echo ----------------------------------------
python quick_setup.py
if errorlevel 1 (
    echo ERROR: Setup failed!
    pause
    exit /b 1
)
echo SUCCESS: Demo user created (demo@smartstock.com / demo123)
echo.

echo [3/4] Importing CSV data...
echo ----------------------------------------
python import_csv_data.py
if errorlevel 1 (
    echo ERROR: CSV import failed!
    pause
    exit /b 1
)
echo SUCCESS: 20 products imported!
echo.

echo ================================================================================
echo   SETUP COMPLETE!
echo ================================================================================
echo.
echo Login Credentials:
echo   Email: demo@smartstock.com
echo   Password: demo123
echo.
echo [4/4] Starting Django server...
echo ----------------------------------------
echo Server will open at: http://127.0.0.1:8000/
echo.
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver
