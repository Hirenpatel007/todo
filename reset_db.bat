@echo off
echo Resetting database...
del db.sqlite3
py manage.py migrate
echo.
echo Database reset complete!
echo Now create a superuser:
echo py manage.py createsuperuser
pause
