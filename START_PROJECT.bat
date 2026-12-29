@echo off
cls
echo ================================================================
echo           SmartStock - AI Inventory Management System
echo ================================================================
echo.
echo Setting up the project...
echo.

REM Run setup script
python setup_and_run.py

echo.
echo ================================================================
echo Starting Django Development Server...
echo ================================================================
echo.
echo Server will be available at: http://127.0.0.1:8000/
echo.
echo Press Ctrl+C to stop the server
echo.
pause
echo.

python manage.py runserver

pause
