# Create Database Using Command Line (No pgAdmin Needed!)

Since pgAdmin is not working, we'll use the command line instead. It's actually simpler!

## Step 1: Open Command Prompt

1. Press `Windows Key + R`
2. Type: `cmd`
3. Press `Enter`
4. **Right-click** on the Command Prompt window title bar
5. Select **"Run as administrator"** (important!)

## Step 2: Navigate to PostgreSQL Bin Folder

Copy and paste this command:

```cmd
cd "C:\Program Files\PostgreSQL\18\bin"
```

(If you have a different version, change `18` to your version number)

## Step 3: Connect to PostgreSQL

Run this command:

```cmd
psql -U postgres
```

It will ask for your password. **Enter the password you set during PostgreSQL installation.**

## Step 4: Create the Database

Once connected (you'll see `postgres=#`), type:

```sql
CREATE DATABASE stockmaster_db;
```

Press Enter. You should see: `CREATE DATABASE`

## Step 5: Verify Database Was Created

Type:

```sql
\l
```

You should see `stockmaster_db` in the list!

## Step 6: Exit

Type:

```sql
\q
```

Press Enter.

✅ **Done!** Database is created!

---

## Alternative: One-Line Command

If you know your password, you can do it all in one command:

```cmd
cd "C:\Program Files\PostgreSQL\18\bin" && psql -U postgres -c "CREATE DATABASE stockmaster_db;"
```

Then enter your password when prompted.

