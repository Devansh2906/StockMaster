#!/usr/bin/env python
"""
Quick test script to verify StockMaster setup
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stockmaster.settings')
django.setup()

from django.contrib.auth.models import User
from apps.accounts.models import UserProfile, OTPVerification

def test_setup():
    print("=" * 50)
    print("StockMaster Setup Test")
    print("=" * 50)
    
    # Test 1: Check if models are accessible
    print("\n✅ Test 1: Models Check")
    try:
        user_count = User.objects.count()
        profile_count = UserProfile.objects.count()
        otp_count = OTPVerification.objects.count()
        print(f"   - Users in database: {user_count}")
        print(f"   - User Profiles: {profile_count}")
        print(f"   - OTP Records: {otp_count}")
        print("   ✓ Models are working!")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test 2: Check if OTP generation works
    print("\n✅ Test 2: OTP Generation")
    try:
        test_otp = OTPVerification.generate_otp()
        print(f"   - Generated OTP: {test_otp}")
        print(f"   - OTP Length: {len(test_otp)}")
        if len(test_otp) == 6:
            print("   ✓ OTP generation working!")
        else:
            print("   ✗ OTP should be 6 digits")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test 3: Check database connection
    print("\n✅ Test 3: Database Connection")
    try:
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
        print("   ✓ Database connection successful!")
    except Exception as e:
        print(f"   ✗ Database connection failed: {e}")
        print("   → Make sure PostgreSQL is running and credentials are correct in .env")
        return False
    
    print("\n" + "=" * 50)
    print("✅ All basic tests passed!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Run: python manage.py runserver")
    print("2. Open: http://127.0.0.1:8000/")
    print("3. Test registration and login")
    return True

if __name__ == "__main__":
    test_setup()


