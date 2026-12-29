@echo off
cd /d "d:\Smart Inventory Django"
python manage.py makemigrations
python manage.py migrate
pause
