@echo off
echo ========================================
echo StockMaster Database Setup
echo ========================================
echo.
echo This script will help you create the database.
echo.
echo Step 1: You need to run this command in PostgreSQL:
echo.
echo    CREATE DATABASE stockmaster_db;
echo.
echo Step 2: Press any key to open pgAdmin or continue...
pause
echo.
echo To create database using psql:
echo 1. Open Command Prompt as Administrator
echo 2. Navigate to: C:\Program Files\PostgreSQL\18\bin
echo 3. Run: psql -U postgres
echo 4. Enter your PostgreSQL password
echo 5. Run: CREATE DATABASE stockmaster_db;
echo 6. Run: \q to exit
echo.
echo Or use pgAdmin GUI:
echo 1. Open pgAdmin
echo 2. Right-click on Databases
echo 3. Create - Database
echo 4. Name: stockmaster_db
echo 5. Click Save
echo.
pause


