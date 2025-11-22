# PostgreSQL Setup Guide for StockMaster

## Step-by-Step PostgreSQL Setup

### Step 1: Start PostgreSQL Service

**On Windows:**
1. Open Services (Press `Win + R`, type `services.msc`)
2. Find "postgresql-x64-XX" service
3. Right-click → Start (if not running)

**Or use Command Prompt (as Administrator):**
```cmd
net start postgresql-x64-XX
```
(Replace XX with your PostgreSQL version number)

### Step 2: Access PostgreSQL

**Option A: Using psql (Command Line)**
1. Open Command Prompt or PowerShell
2. Navigate to PostgreSQL bin folder (usually):
   ```
   cd "C:\Program Files\PostgreSQL\XX\bin"
   ```
3. Run:
   ```
   psql -U postgres
   ```
4. Enter the password you set during PostgreSQL installation

**Option B: Using pgAdmin (GUI)**
1. Open pgAdmin from Start Menu
2. Connect to your PostgreSQL server
3. Enter password when prompted

### Step 3: Create Database

Once connected to PostgreSQL, run:

```sql
CREATE DATABASE stockmaster_db;
```

To verify:
```sql
\l
```
(You should see `stockmaster_db` in the list)

### Step 4: Create .env File

Create a `.env` file in your project root (`D:\STOCK_MASTER\.env`) with:

```env
SECRET_KEY=django-insecure-change-this-in-production-12345
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=stockmaster_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password_here
DB_HOST=localhost
DB_PORT=5432

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

**Important:** Replace `your_postgres_password_here` with your actual PostgreSQL password!

### Step 5: Run Migrations

```bash
python manage.py migrate
```

### Step 6: Test the Setup

```bash
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

## Quick Commands Reference

```sql
-- List all databases
\l

-- Connect to a database
\c stockmaster_db

-- List all tables
\dt

-- Exit psql
\q
```

## Troubleshooting

### "password authentication failed"
- Check your PostgreSQL password in `.env` file
- Make sure you're using the correct username (usually `postgres`)

### "database does not exist"
- Run: `CREATE DATABASE stockmaster_db;` in psql

### "could not connect to server"
- Make sure PostgreSQL service is running
- Check if port 5432 is correct


