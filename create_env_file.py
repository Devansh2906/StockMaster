#!/usr/bin/env python
"""
Script to create .env file for StockMaster
"""
import os

print("=" * 60)
print("StockMaster - Environment File Setup")
print("=" * 60)
print()

# Get PostgreSQL password
db_password = input("Enter your PostgreSQL password (for user 'postgres'): ").strip()

if not db_password:
    print("⚠️  Password cannot be empty!")
    exit(1)

# Get email (optional)
print("\nEmail Configuration (for OTP - optional, press Enter to skip):")
email_user = input("Email address (e.g., your-email@gmail.com): ").strip()
email_password = input("Email app password (leave empty to use console backend): ").strip()

# Create .env content
env_content = f"""SECRET_KEY=django-insecure-change-this-in-production-{os.urandom(32).hex()}
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DB_NAME=stockmaster_db
DB_USER=postgres
DB_PASSWORD={db_password}
DB_HOST=localhost
DB_PORT=5432

# Email Configuration (for OTP)
"""

if email_user and email_password:
    env_content += f"""EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER={email_user}
EMAIL_HOST_PASSWORD={email_password}
DEFAULT_FROM_EMAIL={email_user}
"""
else:
    env_content += """EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
# OTP codes will be printed to console when using console backend
"""

# Write .env file
env_path = ".env"
try:
    with open(env_path, 'w') as f:
        f.write(env_content)
    print(f"\n✅ Successfully created {env_path} file!")
    print("\n📝 Next steps:")
    print("1. Make sure database 'stockmaster_db' is created in PostgreSQL")
    print("2. Run: python manage.py migrate")
    print("3. Run: python manage.py runserver")
    print("\n💡 To create database:")
    print("   - Use pgAdmin GUI, or")
    print("   - Run: psql -U postgres")
    print("   - Then: CREATE DATABASE stockmaster_db;")
except Exception as e:
    print(f"\n❌ Error creating .env file: {e}")


