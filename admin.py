#!/usr/bin/env python3
"""
Script to make YeXiu_22 an admin user.
This script updates the user's role in the database to 'admin'.
"""

import sys
import os

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from db import db, users_collection, ph
from datetime import datetime, timezone

def make_user_admin(username):
    """Make a user an admin by updating their role."""
    
    # Check if user exists
    user = users_collection.find_one({"username": username})
    
    if not user:
        print(f"❌ User '{username}' not found in database.")
        
        # Ask if we should create the user
        create_user = input(f"Would you like to create user '{username}' as admin? (y/N): ").lower().strip()
        
        if create_user == 'y':
            # Generate a default password (user should change this)
            default_password = "admin123"  # This should be changed on first login
            hashed_password = ph.hash(default_password)
            
            new_user = {
                "username": username,
                "email": f"{username}@example.com",  # Default email
                "password": hashed_password,
                "role": "admin",
                "active": True,
                "createdAt": datetime.now(timezone.utc),
                "last_login": None
            }
            
            users_collection.insert_one(new_user)
            print(f"✅ User '{username}' created as admin with default password: {default_password}")
            print("⚠️  IMPORTANT: User should change password on first login!")
            return True
        else:
            print("❌ Operation cancelled.")
            return False
    
    # Check current role
    current_role = user.get('role', 'viewer')
    print(f"ℹ️  Current role for '{username}': {current_role}")
    
    if current_role == 'admin':
        print(f"ℹ️  User '{username}' is already an admin.")
        return True
    
    # Update user role to admin
    result = users_collection.update_one(
        {"username": username},
        {
            "$set": {
                "role": "admin",
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully made '{username}' an admin!")
        return True
    else:
        print(f"❌ Failed to update user '{username}' role.")
        return False

def main():
    """Main function to make YeXiu_22 an admin."""
    username = "YeXiu_22"
    
    print(f"🔧 Making '{username}' an admin...")
    print("=" * 50)
    
    success = make_user_admin(username)
    
    if success:
        print("=" * 50)
        print("✅ Operation completed successfully!")
        
        # Verify the change
        user = users_collection.find_one({"username": username})
        if user:
            print(f"✅ Verified: '{username}' role is now '{user.get('role', 'unknown')}'")
    else:
        print("=" * 50)
        print("❌ Operation failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()