@echo off
echo ========================================
echo Fixing Database - Creating New Tables
echo ========================================
echo.

echo Step 1: Making migrations...
py manage.py makemigrations todo
echo.

echo Step 2: Applying migrations...
py manage.py migrate
echo.

echo ========================================
echo Database Fixed!
echo ========================================
echo.
echo You can now run: py manage.py runserver
echo.
pause
