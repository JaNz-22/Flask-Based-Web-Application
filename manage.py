#!/usr/bin/env python3
"""
User Management Script for One Autumn Leaf
This script allows you to manage user roles and permissions.
"""

import sys
import os
import argparse

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from db import db, users_collection, ph
from datetime import datetime, timezone

def list_users():
    """List all users and their roles."""
    users = list(users_collection.find({}, {"password": 0}))  # Exclude password
    
    if not users:
        print("No users found in database.")
        return
    
    print(f"{'Username':<20} {'Role':<10} {'Email':<30} {'Active':<8} {'Last Login':<20}")
    print("=" * 90)
    
    for user in users:
        username = user.get('username', 'N/A')
        role = user.get('role', 'viewer')
        email = user.get('email', 'N/A')
        active = 'Yes' if user.get('active', True) else 'No'
        last_login = user.get('last_login', 'Never')
        
        print(f"{username:<20} {role:<10} {email:<30} {active:<8} {last_login:<20}")

def change_user_role(username, new_role):
    """Change a user's role."""
    valid_roles = ['admin', 'viewer', 'moderator']  # Add more roles as needed
    
    if new_role not in valid_roles:
        print(f"❌ Invalid role '{new_role}'. Valid roles are: {', '.join(valid_roles)}")
        return False
    
    user = users_collection.find_one({"username": username})
    
    if not user:
        print(f"❌ User '{username}' not found.")
        return False
    
    current_role = user.get('role', 'viewer')
    
    if current_role == new_role:
        print(f"ℹ️  User '{username}' already has role '{new_role}'.")
        return True
    
    result = users_collection.update_one(
        {"username": username},
        {
            "$set": {
                "role": new_role,
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully changed '{username}' role from '{current_role}' to '{new_role}'!")
        return True
    else:
        print(f"❌ Failed to update user '{username}' role.")
        return False

def activate_user(username):
    """Activate a user account."""
    result = users_collection.update_one(
        {"username": username},
        {
            "$set": {
                "active": True,
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )
    
    if result.modified_count > 0:
        print(f"✅ User '{username}' has been activated.")
        return True
    else:
        print(f"❌ Failed to activate user '{username}' or user not found.")
        return False

def deactivate_user(username):
    """Deactivate a user account."""
    result = users_collection.update_one(
        {"username": username},
        {
            "$set": {
                "active": False,
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )
    
    if result.modified_count > 0:
        print(f"✅ User '{username}' has been deactivated.")
        return True
    else:
        print(f"❌ Failed to deactivate user '{username}' or user not found.")
        return False

def create_user(username, email, role='viewer', password=None):
    """Create a new user."""
    if users_collection.find_one({"username": username}):
        print(f"❌ User '{username}' already exists.")
        return False
    
    if users_collection.find_one({"email": email}):
        print(f"❌ Email '{email}' is already in use.")
        return False
    
    if not password:
        password = f"{username}123"  # Default password
    
    hashed_password = ph.hash(password)
    
    new_user = {
        "username": username,
        "email": email,
        "password": hashed_password,
        "role": role,
        "active": True,
        "createdAt": datetime.now(timezone.utc),
        "last_login": None
    }
    
    users_collection.insert_one(new_user)
    print(f"✅ User '{username}' created with role '{role}' and password '{password}'")
    print("⚠️  User should change password on first login!")
    return True

def main():
    parser = argparse.ArgumentParser(description='Manage users in One Autumn Leaf system')
    parser.add_argument('action', choices=['list', 'role', 'activate', 'deactivate', 'create'], 
                       help='Action to perform')
    parser.add_argument('--username', '-u', help='Username to operate on')
    parser.add_argument('--role', '-r', help='New role for user (admin, viewer, moderator)')
    parser.add_argument('--email', '-e', help='Email for new user')
    parser.add_argument('--password', '-p', help='Password for new user (optional)')
    
    args = parser.parse_args()
    
    if args.action == 'list':
        print("📋 Listing all users:")
        print("=" * 50)
        list_users()
        
    elif args.action == 'role':
        if not args.username or not args.role:
            print("❌ Username and role are required for role change.")
            sys.exit(1)
        change_user_role(args.username, args.role)
        
    elif args.action == 'activate':
        if not args.username:
            print("❌ Username is required for activation.")
            sys.exit(1)
        activate_user(args.username)
        
    elif args.action == 'deactivate':
        if not args.username:
            print("❌ Username is required for deactivation.")
            sys.exit(1)
        deactivate_user(args.username)
        
    elif args.action == 'create':
        if not args.username or not args.email:
            print("❌ Username and email are required for user creation.")
            sys.exit(1)
        role = args.role or 'viewer'
        create_user(args.username, args.email, role, args.password)

if __name__ == "__main__":
    main()