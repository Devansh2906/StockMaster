# 📧 How to Get Your OTP Code

## ⚠️ Important: OTP Codes are in the TERMINAL, NOT Email!

Since we're using **console email backend** for testing, OTP codes are **printed in the terminal** where you run the server.

---

## 🔍 Where to Find OTP

### Step 1: Look at Your Terminal
The terminal window where you ran:
```bash
python manage.py runserver
```

### Step 2: Find the Email Output
After clicking "Send OTP", you'll see something like:

```
Content-Type: text/plain; charset="utf-8"
MIME-Version: 1.0
Content-Transfer-Encoding: 7bit
Subject: StockMaster - Registration OTP
From: noreply@stockmaster.com
To: your-email@example.com
Date: Sat, 22 Nov 2025 07:55:21 -0000

Your registration OTP is: 750384
This OTP will expire in 10 minutes.
```

### Step 3: Copy the 6-Digit Number
The OTP is the **6-digit number** after "Your registration OTP is:"

In the example above: **750384**

---

## ✅ Quick Steps

1. **Click "Send OTP"** on registration page
2. **Look at terminal** (where server is running)
3. **Find the line:** `Your registration OTP is: XXXXXX`
4. **Copy the 6-digit number**
5. **Paste it in the OTP field** on the registration form

---

## 💡 Tips

- **Keep terminal visible** - Don't minimize it!
- **OTP expires in 10 minutes** - Use it quickly
- **Each OTP is unique** - Request a new one if it expires
- **Scroll up in terminal** if you don't see it immediately

---

## 🎯 Example

**Terminal Output:**
```
Your registration OTP is: 123456
```

**What to do:**
- Copy: `123456`
- Paste in OTP field on registration form

---

## 🔄 If You Don't See OTP

1. Make sure server is running
2. Check terminal window (not browser)
3. Scroll up in terminal
4. Click "Send OTP" again if needed

---

**Remember: OTP is in TERMINAL, not email!** terminal

