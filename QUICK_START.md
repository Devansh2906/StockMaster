# 🚀 Quick Start Guide - StockMaster Setup

## Step 1: Create Database in PostgreSQL

You have **two options** to create the database:

### Option A: Using pgAdmin (Easiest - GUI)

1. **Open pgAdmin** (search for "pgAdmin" in Windows Start Menu)
2. **Enter your PostgreSQL password** when prompted (the one you set during installation)
3. **Expand** "Servers" → "PostgreSQL 18" (or your version)
4. **Right-click** on "Databases"
5. **Select** "Create" → "Database..."
6. **Enter name:** `stockmaster_db`
7. **Click** "Save"

✅ Database created!

### Option B: Using Command Line (psql)

1. **Open Command Prompt** (as Administrator)
2. **Navigate to PostgreSQL bin folder:**
   ```
   cd "C:\Program Files\PostgreSQL\18\bin"
   ```
   (Replace 18 with your version if different)

3. **Connect to PostgreSQL:**
   ```
   psql -U postgres
   ```

4. **Enter your PostgreSQL password** when prompted

5. **Create the database:**
   ```sql
   CREATE DATABASE stockmaster_db;
   ```

6. **Verify it was created:**
   ```sql
   \l
   ```
   (You should see `stockmaster_db` in the list)

7. **Exit:**
   ```sql
   \q
   ```

---

## Step 2: Create .env File

I'll help you create this automatically. Just run the script I created!

---

## Step 3: Run Migrations

After creating the database and .env file, run:
```bash
python manage.py migrate
```

---

## Step 4: Start the Server

```bash
python manage.py runserver
```

---

## Step 5: Test the Application

Open your browser and go to:
- **http://127.0.0.1:8000/** - Landing page
- **http://127.0.0.1:8000/auth/register/** - Registration
- **http://127.0.0.1:8000/auth/login/** - Login

---

## 🎯 What You Need to Know

- **PostgreSQL Password:** The password you set when installing PostgreSQL
- **Database Name:** `stockmaster_db` (we'll create this)
- **Username:** Usually `postgres` (default)
- **Port:** Usually `5432` (default)

---

## ❓ Need Help?

If you get stuck at any step, let me know and I'll help you!

