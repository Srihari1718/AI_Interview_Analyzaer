from fastapi import APIRouter, Form, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..models import User
from ..schemas import RegisterSchema, LoginSchema
from ..auth import hash_password, verify_password, create_token
from ..dependencies import get_db

router = APIRouter(prefix="", tags=["frontend"])

@router.post("/register", include_in_schema=False)
async def register_form(
    username: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    """Handle form-based registration"""
    if age < 18:
        raise HTTPException(status_code=400, detail="Age must be 18+")
    
    # Check if user already exists
    existing_user = db.query(User).filter(
        (User.username == username) | (User.email == email)
    ).first()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Username or email already exists")

    user = User(
        username=username,
        email=email,
        password=hash_password(password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Redirect to login with success message
    return RedirectResponse(url="/login?registered=success", status_code=302)

@router.post("/login", include_in_schema=False)
async def login_form(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    """Handle form-based login"""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    if not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_token(user.username)
    
    # Redirect to dashboard with token in query param
    # In production, use secure HTTP-only cookies
    return RedirectResponse(url=f"/dashboard?token={token}&user_id={user.id}", status_code=302)
