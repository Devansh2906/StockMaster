@echo off
echo ========================================
echo StockMaster - Complete Setup
echo ========================================
echo.

echo Step 1: Creating .env file...
echo.
python create_env_file.py

echo.
echo ========================================
echo Step 2: Database Setup
echo ========================================
echo.
echo IMPORTANT: Make sure you have created the database 'stockmaster_db' in PostgreSQL!
echo.
echo If you haven't created it yet:
echo 1. Open pgAdmin
echo 2. Right-click on Databases
echo 3. Create - Database
echo 4. Name: stockmaster_db
echo 5. Click Save
echo.
pause

echo.
echo ========================================
echo Step 3: Running Migrations
echo ========================================
echo.
python manage.py migrate

echo.
echo ========================================
echo Step 4: Creating Superuser (Optional)
echo ========================================
echo.
set /p create_super="Do you want to create a superuser? (y/n): "
if /i "%create_super%"=="y" (
    python manage.py createsuperuser
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo    python manage.py runserver
echo.
echo Then open: http://127.0.0.1:8000/
echo.
pause

