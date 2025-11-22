# 📋 Step-by-Step Setup Guide

## ✅ Step 1: Create Database in PostgreSQL

### Using pgAdmin (Recommended - Easiest)

1. **Open pgAdmin**
   - Press `Windows Key` and search for "pgAdmin"
   - Click on "pgAdmin 4"

2. **Enter Password**
   - When pgAdmin opens, it will ask for your PostgreSQL password
   - Enter the password you set during PostgreSQL installation
   - Click "OK"

3. **Navigate to Databases**
   - On the left side, you'll see a tree structure
   - Expand: **Servers** → **PostgreSQL 18** (or your version)
   - You'll see "Databases" folder

4. **Create New Database**
   - **Right-click** on "Databases"
   - Select **"Create"** → **"Database..."**

5. **Name the Database**
   - In the "Database" field, type: `stockmaster_db`
   - Click **"Save"** button at the bottom

✅ **Done!** Your database is created!

---

## ✅ Step 2: Create .env File

Run this command in your project folder:

```bash
python create_env_file.py
```

**What it will ask:**
- PostgreSQL password (the one you use for pgAdmin)
- Email (optional - press Enter to skip)

This creates the `.env` file with all your settings.

---

## ✅ Step 3: Run Migrations

This creates all the tables in your database:

```bash
python manage.py migrate
```

You should see output like:
```
Operations to perform:
  Apply all migrations: admin, auth, accounts, ...
Running migrations:
  ...
```

---

## ✅ Step 4: Start the Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

---

## ✅ Step 5: Test the Application

Open your web browser and go to:

**http://127.0.0.1:8000/**

You should see the StockMaster landing page!

---

## 🎯 Quick Test Checklist

- [ ] Database `stockmaster_db` created in pgAdmin
- [ ] `.env` file created (run `python create_env_file.py`)
- [ ] Migrations run successfully (`python manage.py migrate`)
- [ ] Server starts (`python manage.py runserver`)
- [ ] Can access http://127.0.0.1:8000/
- [ ] Can see registration page at http://127.0.0.1:8000/auth/register/

---

## 🆘 Troubleshooting

### "password authentication failed"
→ Check your PostgreSQL password in the `.env` file

### "database does not exist"
→ Make sure you created `stockmaster_db` in pgAdmin

### "could not connect to server"
→ Make sure PostgreSQL service is running (check Windows Services)

---

## 📝 What's Working After Setup

✅ **Landing Page** - http://127.0.0.1:8000/
✅ **Registration** - http://127.0.0.1:8000/auth/register/
✅ **Login** - http://127.0.0.1:8000/auth/login/
✅ **Password Reset** - http://127.0.0.1:8000/auth/password-reset/

