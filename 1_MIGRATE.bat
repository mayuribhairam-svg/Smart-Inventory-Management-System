@echo off
echo Running migrations...
cd /d "d:\Smart Inventory Django"
python manage.py makemigrations
python manage.py migrate
echo Migrations complete!
pause
