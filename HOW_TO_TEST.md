# 🧪 How to Test StockMaster

## ✅ Server is Running!

Your server is at: **http://127.0.0.1:8000/**

---

## 📋 Step-by-Step Testing Guide

### Test 1: Landing Page

1. **Open your web browser** (Chrome, Firefox, Edge, etc.)
2. **Type in address bar:** `http://127.0.0.1:8000/`
3. **Press Enter**

**What you should see:**
- ✅ "StockMaster" heading with warehouse icon
- ✅ Three feature cards (Product Management, Multi-Warehouse, Low Stock Alerts)
- ✅ "Login" and "Register" buttons

---

### Test 2: Registration (Create Account)

1. **Click "Register" button** or go to: `http://127.0.0.1:8000/auth/register/`

2. **Fill in the registration form:**
   - First Name: `John`
   - Last Name: `Doe`
   - Email: `john@example.com`
   - Phone: `1234567890` (optional)
   - Role: Select `Manager` from dropdown
   - Password: `Test1234!`
   - Confirm Password: `Test1234!`

3. **Click "Send OTP" button** (below the email field)

4. **Check your terminal/console** where the server is running
   - You should see something like:
   ```
   Content-Type: text/plain; charset="utf-8"
   Your registration OTP is: 123456
   ```
   - **Copy this 6-digit OTP code**

5. **Enter the OTP code** in the "OTP Code" field

6. **Check the "Terms accepted" checkbox**

7. **Click "Register" button**

**What should happen:**
- ✅ Redirects to login page
- ✅ Shows success message: "Registration successful! You can now login."

---

### Test 3: Login

1. **Go to login page:** `http://127.0.0.1:8000/auth/login/`
   - Or click "Login" from landing page

2. **Enter your credentials:**
   - Email: `john@example.com` (the one you registered with)
   - Password: `Test1234!`
   - Role: Select `Manager` from dropdown
   - (Optional) Check "Remember me"

3. **Click "Login" button**

**What should happen:**
- ✅ Redirects to landing page
- ✅ Shows welcome message: "Welcome back, John Doe!"

---

### Test 4: Password Reset

1. **On login page, click "Forgot Password?" link**

2. **Enter your email:** `john@example.com`

3. **Click "Send OTP" button**

4. **Check terminal for OTP code** (same as registration)

5. **You'll be redirected to password reset page**

6. **Enter:**
   - OTP code (from terminal)
   - New Password: `NewPass1234!`
   - Confirm New Password: `NewPass1234!`

7. **Click "Reset Password"**

**What should happen:**
- ✅ Redirects to login page
- ✅ Shows: "Your password has been reset successfully"

8. **Try logging in with new password**

---

### Test 5: Admin Panel

1. **Set admin password first:**
   - Open a **new terminal/PowerShell** window
   - Run: `python set_admin_password.py`
   - Enter a password (e.g., `admin123`)

2. **Go to admin panel:** `http://127.0.0.1:8000/admin/`

3. **Login with:**
   - Username: `admin`
   - Password: (the one you just set)

**What you should see:**
- ✅ Django admin interface
- ✅ "User Profiles" section
- ✅ "OTP Verifications" section
- ✅ "Users" section

---

## 🔍 What to Check

### ✅ Success Indicators:

1. **Pages load without errors**
2. **Forms submit successfully**
3. **OTP codes appear in terminal**
4. **Registration creates user**
5. **Login works with registered user**
6. **Password reset works**
7. **Admin panel accessible**

### ❌ Common Issues:

**"Page not found (404)"**
→ Check URL is correct: `http://127.0.0.1:8000/`

**"OTP not received"**
→ Check terminal where server is running - OTP is printed there!

**"Invalid OTP"**
→ Make sure you copied the OTP correctly from terminal
→ OTP expires after 10 minutes

**"User already exists"**
→ Try different email address

**"Cannot connect"**
→ Make sure server is running (`python manage.py runserver`)

---

## 📸 Quick Test Checklist

- [ ] Landing page loads
- [ ] Registration form displays
- [ ] OTP sending works (check terminal)
- [ ] Registration completes
- [ ] Login works
- [ ] Password reset works
- [ ] Admin panel accessible

---

## 🎯 Quick Test URLs

- **Landing:** http://127.0.0.1:8000/
- **Register:** http://127.0.0.1:8000/auth/register/
- **Login:** http://127.0.0.1:8000/auth/login/
- **Password Reset:** http://127.0.0.1:8000/auth/password-reset/
- **Admin:** http://127.0.0.1:8000/admin/

---

## 💡 Pro Tips

1. **Keep terminal visible** - OTP codes appear there!
2. **Use different emails** for multiple test accounts
3. **Check browser console** (F12) for any JavaScript errors
4. **Clear browser cache** if pages don't update

---

**Ready to test? Open http://127.0.0.1:8000/ in your browser!** 🚀

