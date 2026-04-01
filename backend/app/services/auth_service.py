import bcrypt
from app.db.mongo import users_collection
from app.services.jwt_service import create_access_token

def create_user(user):
    existing_user = users_collection.find_one({"email":user.email})

    if existing_user:
        return{"error":"User already exists"}
    
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')

    user_data ={
        "name": user.name,
        "email" : user.email,
        "password" : hashed_password
    }

    users_collection.insert_one(user_data)

    return {"message": "User Registered successfully"}

def login_user(user):
    existing_user = users_collection.find_one({"email":user.email})

    if not existing_user:
        return {"Error": "User not found"}
    
    stored_password = existing_user["password"]
    
    if isinstance(stored_password,bytes):
        stored_password = stored_password.decode("utf-8")

    if not bcrypt.checkpw(
        user.password.encode('utf-8'),
        stored_password.encode("utf-8")
    ):
        return {"error":"Invalid password"}
    
    token = create_access_token({"sub": user.email})

    return{
        "message":"Login successful",
        "access_token":token,
        "token_type":"bearer"
    }