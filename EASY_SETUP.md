# 🚀 Easy Setup - No pgAdmin Needed!

Since pgAdmin isn't working, we'll use the command line. It's actually easier!

## ✅ Method 1: Using the Batch File (Easiest)

1. **Right-click** on `create_db_simple.bat` in your project folder
2. Select **"Run as administrator"**
3. Enter your PostgreSQL password when asked
4. Done! ✅

---

## ✅ Method 2: Manual Command Line

### Step 1: Open PowerShell as Administrator

1. Press `Windows Key`
2. Type: `PowerShell`
3. **Right-click** on "Windows PowerShell"
4. Select **"Run as administrator"**

### Step 2: Navigate to PostgreSQL

Copy and paste this:

```powershell
cd "C:\Program Files\PostgreSQL\18\bin"
```

### Step 3: Create Database

Run this command:

```powershell
.\psql.exe -U postgres -c "CREATE DATABASE stockmaster_db;"
```

**Enter your PostgreSQL password** when prompted.

You should see: `CREATE DATABASE`

✅ **Database created!**

---

## Next Steps After Creating Database

1. **Create .env file:**
   ```bash
   python create_env_file.py
   ```
   (Enter your PostgreSQL password again)

2. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

3. **Start server:**
   ```bash
   python manage.py runserver
   ```

4. **Open browser:**
   http://127.0.0.1:8000/

---

## 🆘 Troubleshooting

### "psql: error: connection to server failed"
→ Make sure PostgreSQL service is running
→ Check if password is correct

### "CREATE DATABASE: already exists"
→ Database already exists! You can skip this step.

### "permission denied"
→ Make sure you're running as Administrator

