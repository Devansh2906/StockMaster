@echo off
echo ========================================
echo Create StockMaster Database
echo ========================================
echo.
echo This will create the database using command line.
echo.
echo Step 1: Navigate to PostgreSQL bin folder
cd "C:\Program Files\PostgreSQL\18\bin"
echo.
echo Step 2: Connecting to PostgreSQL...
echo You will be asked for your password.
echo.
psql -U postgres -c "CREATE DATABASE stockmaster_db;"
echo.
if %ERRORLEVEL% EQU 0 (
    echo ✅ Database 'stockmaster_db' created successfully!
    echo.
    echo Next steps:
    echo 1. Run: python create_env_file.py
    echo 2. Run: python manage.py migrate
    echo 3. Run: python manage.py runserver
) else (
    echo ❌ Error creating database.
    echo.
    echo Make sure:
    echo - PostgreSQL service is running
    echo - You entered the correct password
    echo - You ran this as Administrator
)
echo.
pause

