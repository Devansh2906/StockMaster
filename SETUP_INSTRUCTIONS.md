# StockMaster Setup Instructions

## Quick Start Guide

### 1. Database Setup (PostgreSQL)

Before running migrations, make sure PostgreSQL is installed and running:

1. **Create a database:**
   ```sql
   CREATE DATABASE stockmaster_db;
   ```

2. **Update `.env` file** (create it if it doesn't exist) with your PostgreSQL credentials:
   ```env
   DB_NAME=stockmaster_db
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

### 2. Email Configuration (for OTP)

For OTP emails to work, configure email settings in `.env`:

```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

**Note:** For Gmail, you need to generate an "App Password" from your Google Account settings.

### 3. Run Migrations

Once PostgreSQL is configured:

```bash
python manage.py migrate
```

### 4. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

### 6. Access the Application

- **Landing Page:** http://127.0.0.1:8000/
- **Register:** http://127.0.0.1:8000/auth/register/
- **Login:** http://127.0.0.1:8000/auth/login/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## Features Implemented

✅ **User Registration**
- Email-based registration
- OTP verification via email
- Role selection (Manager/Warehouse Staff)
- Password strength validation

✅ **User Login**
- Email and password authentication
- Role-based access control
- Remember me functionality
- Session management

✅ **Password Reset**
- OTP-based password reset
- Email verification
- Secure password update

## Testing Without Email

If you want to test without configuring email, the OTP will be printed to the console (when using console email backend). Check the terminal/console where you run `python manage.py runserver` to see the OTP codes.

## Troubleshooting

### Database Connection Error

If you see "password authentication failed":
1. Check your PostgreSQL is running
2. Verify database credentials in `.env`
3. Make sure the database `stockmaster_db` exists

### Email Not Sending

1. Check `.env` email configuration
2. For Gmail, use App Password (not regular password)
3. Check console output for OTP codes (if using console backend)

### Migration Errors

If migrations fail:
```bash
python manage.py makemigrations --empty accounts
python manage.py migrate
```

## Next Steps

After setting up authentication, you can proceed with:
- Product Management
- Inventory Operations
- Dashboard Implementation
- Stock Tracking


