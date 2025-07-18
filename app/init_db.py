from db import db, users_collection, ph
from bson.objectid import ObjectId

def insert_role(role_name):
    role = db.roles.find_one({"name": role_name})
    if not role:
        role_id = db.roles.insert_one({"name": role_name}).inserted_id
        print(f"✅ Inserted role: {role_name}")
    else:
        role_id = role["_id"]
        print(f"ℹ️ Role already exists: {role_name}")
    return role_id

def insert_user(username, password, role_id):
    if not users_collection.find_one({"username": username}):
        hashed_password = ph.hash(password)
        users_collection.insert_one({
            "username": username,
            "password": hashed_password,
            "role_id": role_id
        })
        print(f"✅ User '{username}' created with role ID '{role_id}'")
    else:
        print(f"ℹ️ User '{username}' already exists")

# Main execution
role_name = "admin"
username = "YeXiu_22"
password = "$argon2id$v=19$m=65536,t=3,p=4$dV9SrTxIcM6aigD0OHEygQ$vnSCMAiwqUmGKpKzA21f3llZ82H5Czi3ETIn5lhtl1U"

role_id = insert_role(role_name)
insert_user(username, password, role_id)

