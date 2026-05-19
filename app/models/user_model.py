from app import mongo
import bcrypt
from bson import ObjectId

class User:
    collection = "users"

    @staticmethod
    def create_user(email, password, name=None, location=None):
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        user_data = {
            "email": email,
            "password": hashed_password,
            "name": name if name else email.split('@')[0],
            "location": location if location else "India"
        }
        return mongo.db[User.collection].insert_one(user_data)

    @staticmethod
    def find_by_email(email):
        return mongo.db[User.collection].find_one({"email": email})

    @staticmethod
    def check_password(email, password):
        user = User.find_by_email(email)
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password']):
            return True
        return False

    @staticmethod
    def update_user(user_id, data):
        return mongo.db[User.collection].update_one(
            {"_id": ObjectId(user_id)},
            {"$set": data}
        )

    @staticmethod
    def get_all_users():
        return list(mongo.db[User.collection].find())
