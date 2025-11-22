# StockMaster - Testing Guide

## ✅ What's Working

### 1. **Landing Page** (`/`)
   - Welcome page with feature highlights
   - Links to Login and Register

### 2. **User Registration** (`/auth/register/`)
   - Form with: First Name, Last Name, Email, Phone, Role, Password
   - OTP email verification
   - Terms acceptance checkbox
   - AJAX OTP sending

### 3. **User Login** (`/auth/login/`)
   - Email and password authentication
   - Role selection (Manager/Warehouse Staff)
   - Remember me checkbox
   - Forgot password link

### 4. **Password Reset** (`/auth/password-reset/`)
   - Email input for OTP request
   - OTP verification page
   - New password setup

### 5. **Database Models**
   - UserProfile (extends User)
   - OTPVerification (for email OTPs)

## 🧪 How to Test

### Step 1: Set Up Database (Required)

**Option A: Use PostgreSQL (Recommended)**
1. Make sure PostgreSQL is running
2. Create database:
   ```sql
   CREATE DATABASE stockmaster_db;
   ```
3. Create `.env` file in project root:
   ```env
   SECRET_KEY=django-insecure-test-key-change-in-production
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   
   DB_NAME=stockmaster_db
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   DB_HOST=localhost
   DB_PORT=5432
   
   EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
   ```

**Option B: Use SQLite (Quick Testing)**
- Temporarily change database in `stockmaster/settings.py` to SQLite for quick testing

### Step 2: Run Migrations

```bash
python manage.py migrate
```

### Step 3: Start the Server

```bash
python manage.py runserver
```

### Step 4: Test Each Feature

#### Test 1: Landing Page
1. Open browser: http://127.0.0.1:8000/
2. ✅ Should see "StockMaster" heading and feature cards
3. ✅ Should see "Login" and "Register" buttons

#### Test 2: Registration
1. Click "Register" or go to: http://127.0.0.1:8000/auth/register/
2. Fill in the form:
   - First Name: John
   - Last Name: Doe
   - Email: john@example.com
   - Phone: 1234567890
   - Role: Manager
   - Password: Test1234!
   - Confirm Password: Test1234!
3. Click "Send OTP" button
4. ✅ Check console/terminal - OTP code will be printed there
5. Enter the OTP code
6. Check "Terms accepted"
7. Click "Register"
8. ✅ Should redirect to login page with success message

#### Test 3: Login
1. Go to: http://127.0.0.1:8000/auth/login/
2. Enter:
   - Email: john@example.com
   - Password: Test1234!
   - Role: Manager
3. Click "Login"
4. ✅ Should redirect to landing page with welcome message

#### Test 4: Password Reset
1. On login page, click "Forgot Password?"
2. Enter email: john@example.com
3. Click "Send OTP"
4. ✅ Check console for OTP code
5. Enter OTP and new password
6. ✅ Should redirect to login page

#### Test 5: Admin Panel
1. Create superuser: `python manage.py createsuperuser`
2. Go to: http://127.0.0.1:8000/admin/
3. Login with superuser credentials
4. ✅ Should see UserProfile and OTPVerification models

## 🔍 What to Check

### Console Output (for OTP)
When using `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`, OTP codes will appear in the terminal where you run `python manage.py runserver`.

Look for output like:
```
Content-Type: text/plain; charset="utf-8"
Your registration OTP is: 123456
```

### Database Check
After registration, check database:
```sql
SELECT * FROM auth_user;
SELECT * FROM accounts_userprofile;
SELECT * FROM accounts_otpverification;
```

### Browser Console
Open browser DevTools (F12) and check:
- No JavaScript errors
- AJAX requests working (Network tab)
- Forms submitting correctly

## ⚠️ Common Issues

### Issue: "password authentication failed"
**Solution:** Check PostgreSQL credentials in `.env`

### Issue: "No module named 'decouple'"
**Solution:** Run `pip install python-decouple`

### Issue: OTP not received
**Solution:** 
- Check console output (if using console backend)
- Check email spam folder (if using SMTP)
- Verify email settings in `.env`

### Issue: "Template not found"
**Solution:** Make sure `templates/` folder exists and `TEMPLATES` in settings.py points to it

## 📝 Quick Test Checklist

- [ ] Server starts without errors
- [ ] Landing page loads
- [ ] Registration form displays
- [ ] OTP sending works (check console)
- [ ] Registration completes successfully
- [ ] Login works with registered user
- [ ] Password reset works
- [ ] Admin panel accessible


