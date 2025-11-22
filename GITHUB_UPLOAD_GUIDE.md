# Guide to Upload StockMaster Project to GitHub

## Prerequisites
1. Install Git from https://git-scm.com/download/win
2. Have a GitHub account (https://github.com/Devansh2906)

## Step-by-Step Instructions

### Option 1: Using Git Command Line (Recommended)

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/download/win
   - Install with default settings
   - Restart your terminal/PowerShell after installation

2. **Open PowerShell/Terminal in the project folder**:
   ```powershell
   cd D:\STOCK_MASTER
   ```

3. **Initialize Git repository** (if not already initialized):
   ```powershell
   git init
   ```

4. **Add all files**:
   ```powershell
   git add .
   ```

5. **Create initial commit**:
   ```powershell
   git commit -m "Initial commit: StockMaster Inventory Management System"
   ```

6. **Add remote repository**:
   ```powershell
   git remote add origin https://github.com/Devansh2906/StockMaster.git
   ```

7. **Rename default branch to main** (if needed):
   ```powershell
   git branch -M main
   ```

8. **Push to GitHub**:
   ```powershell
   git push -u origin main
   ```

   **Note**: You'll be prompted for your GitHub username and password/token.
   - For password: Use a Personal Access Token (not your GitHub password)
   - Create token at: https://github.com/settings/tokens
   - Select scopes: `repo` (full control of private repositories)

### Option 2: Using GitHub Desktop

1. **Download GitHub Desktop**: https://desktop.github.com/
2. **Install and sign in** with your GitHub account
3. **File → Add Local Repository**
4. **Browse to**: `D:\STOCK_MASTER`
5. **Click "Publish repository"**
6. **Repository name**: `StockMaster`
7. **Owner**: `Devansh2906`
8. **Click "Publish Repository"**

### Option 3: Using VS Code

1. **Open VS Code** in the project folder
2. **Install Git extension** (if not already installed)
3. **Source Control** tab (Ctrl+Shift+G)
4. **Click "Initialize Repository"**
5. **Stage all changes** (click + next to "Changes")
6. **Commit** with message: "Initial commit: StockMaster Inventory Management System"
7. **Click "..." → "Publish Branch"**
8. **Select**: `Devansh2906/StockMaster`
9. **Click "OK"**

## Important Notes

### Files NOT uploaded (already in .gitignore):
- `db.sqlite3` (database file)
- `__pycache__/` (Python cache)
- `.env` (environment variables)
- `venv/` or `env/` (virtual environment)
- `media/` (uploaded files)
- `staticfiles/` (collected static files)

### Files that WILL be uploaded:
- All Python source code
- Templates
- Static files (CSS, JS)
- Requirements.txt
- README.md
- Settings files
- Migration files

## After Upload

1. **Verify upload**: Visit https://github.com/Devansh2906/StockMaster
2. **Add README.md** (if not already present) with project description
3. **Add LICENSE** file (if needed)
4. **Update .gitignore** if needed

## Troubleshooting

### If "git is not recognized":
- Install Git from https://git-scm.com/download/win
- Restart PowerShell/Terminal
- Verify: `git --version`

### If authentication fails:
- Use Personal Access Token instead of password
- Create token: https://github.com/settings/tokens
- Use token as password when prompted

### If push is rejected:
```powershell
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## Quick Command Summary

```powershell
# Navigate to project
cd D:\STOCK_MASTER

# Initialize (if needed)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: StockMaster Inventory Management System"

# Add remote
git remote add origin https://github.com/Devansh2906/StockMaster.git

# Push
git branch -M main
git push -u origin main
```

