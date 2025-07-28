import os
import sys
from pymongo import MongoClient
from dotenv import load_dotenv
from argon2 import PasswordHasher

# Load environment variables
load_dotenv()

# Get MongoDB URI from environment
MONGODB_URI = os.getenv("MONGODB_URI")
if not MONGODB_URI:
    sys.exit("❌ ERROR: MONGODB_URI is not set in the environment variables.")

# Initialize MongoDB connection
try:
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    client.server_info()  # Test connection
    db = client["one_autumn_leaf_db"]
    print("✅ Successfully connected to MongoDB.")
except Exception as e:
    sys.exit(f"❌ Failed to connect to MongoDB: {e}")

# Initialize password hasher (Argon2)
ph = PasswordHasher()

# Optional: expose collections directly for convenience
users_collection = db["users"]
logs_collection = db["logs"]  # Future-proofing: for login logs or door access
doors_collection = db["doors"]  # Add this line for storing doors