from fastapi import APIRouter,Depends
from app.schemas.user_schema import UserCreate,UserLogin
from app.services.auth_service import create_user,login_user
from app.services.jwt_service import verify_token 


router = APIRouter()

@router.post("/signup")
def signup(user:UserCreate):
    return create_user(user)

@router.post("/login")
def login(user:UserLogin):
    return login_user(user)


