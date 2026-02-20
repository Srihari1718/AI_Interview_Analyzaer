from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import User
from ..schemas import RegisterSchema, LoginSchema
from ..auth import hash_password, verify_password, create_token
from ..dependencies import get_db

router = APIRouter(prefix="/auth")

@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):
    if data.age < 18:
        raise HTTPException(400, "Age must be 18+")
    
    # Check if user already exists
    existing_user = db.query(User).filter(
        (User.username == data.username) | (User.email == data.email)
    ).first()
    
    if existing_user:
        raise HTTPException(400, "Username or email already exists")

    user = User(
        username=data.username,
        email=data.email,
        password=hash_password(data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"msg": "Registered Successfully", "user_id": user.id}

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if not user:
        raise HTTPException(401, "Invalid username or password")
    
    if not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid username or password")

    token = create_token(user.username)
    return {"token": token, "user_id": user.id, "username": user.username}
