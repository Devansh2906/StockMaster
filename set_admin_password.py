#!/usr/bin/env python
"""
Quick script to set admin password
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stockmaster.settings')
django.setup()

from django.contrib.auth.models import User

try:
    admin = User.objects.get(username='admin')
    password = input("Enter password for admin user: ").strip()
    if password:
        admin.set_password(password)
        admin.save()
        print("✅ Admin password set successfully!")
        print(f"Username: admin")
        print(f"Password: {password}")
    else:
        print("❌ Password cannot be empty!")
except User.DoesNotExist:
    print("❌ Admin user not found. Run: python manage.py createsuperuser")

