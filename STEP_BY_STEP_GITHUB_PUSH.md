# Step-by-Step Guide: Push StockMaster to GitHub

## Step 1: Install Git

1. **Download Git for Windows**:
   - Go to: https://git-scm.com/download/win
   - Click "Download" button
   - The download will start automatically

2. **Install Git**:
   - Run the downloaded `.exe` file
   - Click "Next" through all screens (default settings are fine)
   - When asked about "Choosing the default editor", select "Use Visual Studio Code" or "Nano" (or keep default)
   - Click "Install"
   - Wait for installation to complete
   - Click "Finish"

3. **Verify Installation**:
   - Close and reopen PowerShell/Terminal
   - Type: `git --version`
   - You should see something like: `git version 2.xx.x`

---

## Step 2: Configure Git (First Time Only)

1. **Open PowerShell** in the project folder:
   ```powershell
   cd D:\STOCK_MASTER
   ```

2. **Set your name** (replace with your name):
   ```powershell
   git config --global user.name "Devansh2906"
   ```

3. **Set your email** (replace with your GitHub email):
   ```powershell
   git config --global user.email "your-email@example.com"
   ```

---

## Step 3: Initialize Git Repository

1. **Make sure you're in the project folder**:
   ```powershell
   cd D:\STOCK_MASTER
   ```

2. **Initialize Git**:
   ```powershell
   git init
   ```
   You should see: `Initialized empty Git repository in D:/STOCK_MASTER/.git/`

---

## Step 4: Add All Files

1. **Add all files to Git**:
   ```powershell
   git add .
   ```
   (The dot means "all files in current directory")

2. **Verify files are staged**:
   ```powershell
   git status
   ```
   You should see a list of files in green under "Changes to be committed"

---

## Step 5: Create First Commit

1. **Commit the files**:
   ```powershell
   git commit -m "Initial commit: StockMaster Inventory Management System"
   ```
   You should see: `[main (root-commit) xxxxxxx] Initial commit...`

---

## Step 6: Create GitHub Personal Access Token

**IMPORTANT**: GitHub no longer accepts passwords. You need a Personal Access Token.

1. **Go to GitHub**:
   - Open: https://github.com/settings/tokens
   - Or: GitHub → Your Profile → Settings → Developer settings → Personal access tokens → Tokens (classic)

2. **Generate New Token**:
   - Click "Generate new token" → "Generate new token (classic)"
   - **Note**: Give it a name like "StockMaster Upload"
   - **Expiration**: Choose "90 days" or "No expiration"
   - **Select scopes**: Check the box `repo` (this gives full control of private repositories)
   - Scroll down and click "Generate token"

3. **Copy the Token**:
   - **IMPORTANT**: Copy the token immediately (it looks like: `ghp_xxxxxxxxxxxxxxxxxxxx`)
   - Save it somewhere safe - you won't see it again!

---

## Step 7: Add Remote Repository

1. **Add GitHub as remote**:
   ```powershell
   git remote add origin https://github.com/Devansh2906/StockMaster.git
   ```

2. **Verify remote is added**:
   ```powershell
   git remote -v
   ```
   You should see:
   ```
   origin  https://github.com/Devansh2906/StockMaster.git (fetch)
   origin  https://github.com/Devansh2906/StockMaster.git (push)
   ```

---

## Step 8: Rename Branch to Main

1. **Rename branch** (if needed):
   ```powershell
   git branch -M main
   ```

---

## Step 9: Push to GitHub

1. **Push your code**:
   ```powershell
   git push -u origin main
   ```

2. **When prompted for username**:
   - Enter: `Devansh2906`
   - Press Enter

3. **When prompted for password**:
   - **Paste your Personal Access Token** (the one you copied in Step 6)
   - **NOT your GitHub password!**
   - Press Enter

4. **Wait for upload**:
   - You'll see progress like: `Writing objects: 100% (xxx/xxx)`
   - When done, you'll see: `* [new branch] main -> main`

---

## Step 10: Verify Upload

1. **Open your browser**:
   - Go to: https://github.com/Devansh2906/StockMaster

2. **Check your files**:
   - You should see all your project files
   - README.md should be visible
   - All folders (apps, templates, static, etc.) should be there

---

## Troubleshooting

### Problem: "git is not recognized"
**Solution**: 
- Make sure Git is installed
- Close and reopen PowerShell
- Try: `git --version` to verify

### Problem: "Authentication failed"
**Solution**:
- Make sure you're using Personal Access Token, NOT password
- Token must have `repo` scope checked
- Try creating a new token

### Problem: "remote origin already exists"
**Solution**:
```powershell
git remote remove origin
git remote add origin https://github.com/Devansh2906/StockMaster.git
```

### Problem: "failed to push some refs"
**Solution**:
```powershell
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Problem: "Permission denied"
**Solution**:
- Make sure the repository exists on GitHub
- Make sure you have write access to the repository
- Check your GitHub username is correct

---

## Quick Command Summary

Copy and paste these commands one by one:

```powershell
# Navigate to project
cd D:\STOCK_MASTER

# Initialize Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: StockMaster Inventory Management System"

# Add remote
git remote add origin https://github.com/Devansh2906/StockMaster.git

# Rename branch
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## What Gets Uploaded?

✅ **Will be uploaded**:
- All Python files (.py)
- Templates (.html)
- Static files (CSS, JS)
- Requirements.txt
- README.md
- Settings files
- Migration files
- .gitignore

❌ **Will NOT be uploaded** (because of .gitignore):
- db.sqlite3 (database)
- __pycache__/ (Python cache)
- .env (environment variables)
- venv/ (virtual environment)
- media/ (uploaded files)

---

## Next Steps After Upload

1. **Add a description** to your GitHub repository
2. **Add topics/tags** (Django, Inventory, Management)
3. **Set repository visibility** (Public/Private)
4. **Create releases** for version tracking

---

## Need Help?

If you encounter any errors:
1. Copy the exact error message
2. Check the Troubleshooting section above
3. Make sure all steps were followed correctly

