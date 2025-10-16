@echo off
echo ========================================
echo Todo List - Setup Script
echo ========================================
echo.

echo Step 1: Creating migrations...
py manage.py makemigrations
echo.

echo Step 2: Applying migrations...
py manage.py migrate
echo.

echo Step 3: Creating media directories...
if not exist "media" mkdir media
if not exist "media\avatars" mkdir media\avatars
if not exist "media\attachments" mkdir media\attachments
echo Media directories created!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Create superuser: py manage.py createsuperuser
echo 2. Run server: py manage.py runserver
echo 3. Visit: http://127.0.0.1:8000/register/
echo.
pause
