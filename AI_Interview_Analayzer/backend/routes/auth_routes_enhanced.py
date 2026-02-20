"""
Enhanced Authentication Routes with OTP Support
"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from ..models import User, OTP
from ..schemas import RegisterSchema, LoginSchema
from ..auth import hash_password, verify_password, create_token
from ..dependencies import get_db
from ..services.otp_service import create_otp, verify_otp, get_valid_otp
from ..services.sms_service import send_otp_sms
from ..services.email_service import send_credentials_email
import string
import random
from datetime import datetime

router = APIRouter(prefix="/auth")


# Request/Response Models
class RequestOTPModel(BaseModel):
    mobile: str

class VerifyOTPModel(BaseModel):
    mobile: str
    otp_code: str

class RegisterCompleteModel(BaseModel):
    username: str
    email: str
    password: str
    confirm_password: str
    age: int
    gender: str
    mobile: str

class VerifyMobileOTPModel(BaseModel):
    user_id: int
    mobile: str
    otp_code: str

class ResetPasswordModel(BaseModel):
    mobile: str
    new_password: str
    confirm_password: str


@router.post("/register/request-otp")
def register_request_otp(request: RequestOTPModel, db: Session = Depends(get_db)):
    """
    Request OTP for registration
    """
    mobile = request.mobile
    
    # Check if mobile already registered
    existing_user = db.query(User).filter(User.mobile == mobile).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Mobile number already registered")
    
    # Generate and send OTP
    otp_code = create_otp(db, "registration", mobile=mobile)

    # Try to send via SMS (Twilio); fallback logs OTP
    try:
        send_otp_sms(mobile, otp_code, "registration")
    except Exception:
        pass

    return {"msg": "OTP sent to mobile (if configured)", "mobile": mobile, "otp": otp_code}


@router.post("/register/verify-otp")
def register_verify_otp(request: VerifyOTPModel, db: Session = Depends(get_db)):
    """
    Verify OTP for registration
    """
    if not verify_otp(db, request.otp_code, "registration", mobile=request.mobile):
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    return {"msg": "OTP verified successfully"}


@router.post("/register/complete")
def register_complete(request: RegisterCompleteModel, db: Session = Depends(get_db)):
    """
    Complete registration with all details
    """
    # Validate age
    if request.age < 18:
        raise HTTPException(400, "Age must be 18 or above")
    
    # Validate passwords match
    if request.password != request.confirm_password:
        raise HTTPException(400, "Passwords do not match")
    
    # Check if username/email already exists
    existing = db.query(User).filter(
        (User.username == request.username) | (User.email == request.email)
    ).first()
    
    if existing:
        raise HTTPException(400, "Username or email already taken")
    
    # Verify OTP was verified
    otp = db.query(OTP).filter(
        OTP.mobile == request.mobile,
        OTP.otp_type == "registration",
        OTP.is_verified == True
    ).first()
    
    if not otp:
        raise HTTPException(400, "Please verify OTP first")
    
    # Create user
    user = User(
        username=request.username,
        email=request.email,
        password=hash_password(request.password),
        age=request.age,
        gender=request.gender,
        mobile=request.mobile,
        email_verified=True
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return {
        "msg": "Registration completed successfully",
        "user_id": user.id,
        "redirect": "/login"
    }


@router.post("/register/verify-mobile-otp")
def verify_mobile_otp(request: VerifyMobileOTPModel, db: Session = Depends(get_db)):
    """
    Verify mobile OTP
    """
    if not verify_otp(db, request.otp_code, "mobile_verification", mobile=request.mobile):
        raise HTTPException(400, "Invalid or expired OTP")
    
    # Update user
    user = db.query(User).filter(User.id == request.user_id).first()
    if user:
        user.mobile_verified = True
        db.commit()
    
    return {"msg": "Mobile verified successfully. You can now login."}


@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    """
    Login with username and password
    """
    user = db.query(User).filter(User.username == data.username).first()
    
    if not user:
        raise HTTPException(401, "Invalid username or password")
    
    if not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid username or password")
    
    # Check if mobile is verified (optional, can be enforced)
    # if not user.mobile_verified:
    #     raise HTTPException(403, "Please verify your mobile number to login")
    
    token = create_token(user.username)
    return {
        "token": token,
        "user_id": user.id,
        "username": user.username,
        "email": user.email,
        "profile_pic": user.profile_pic
    }


@router.post("/forgot-password/request")
def forgot_password_request(request: RequestOTPModel, db: Session = Depends(get_db)):
    """
    Request OTP for password reset
    """
    mobile = request.mobile
    user = db.query(User).filter(User.mobile == mobile).first()
    
    if not user:
        # Don't reveal if mobile exists
        return {"msg": "If mobile exists in our system, OTP will be sent", "otp": None}
    
    otp_code = create_otp(db, "forgot_password", mobile=mobile, user_id=user.id)

    try:
        send_otp_sms(mobile, otp_code, "forgot_password")
    except Exception:
        pass

    return {"msg": "OTP sent to mobile (if configured)", "otp": otp_code}


@router.post("/forgot-password/verify-otp")
def forgot_password_verify_otp(request: VerifyOTPModel, db: Session = Depends(get_db)):
    """
    Verify OTP for password reset
    """
    if not verify_otp(db, request.otp_code, "forgot_password", mobile=request.mobile):
        raise HTTPException(400, "Invalid or expired OTP")
    
    return {"msg": "OTP verified. You can now reset your password."}


@router.post("/forgot-password/reset")
def reset_password(request: ResetPasswordModel, db: Session = Depends(get_db)):
    """
    Reset password after OTP verification
    """
    if request.new_password != request.confirm_password:
        raise HTTPException(400, "Passwords do not match")
    
    if len(request.new_password) < 6:
        raise HTTPException(400, "Password must be at least 6 characters")
    
    # Verify OTP was verified
    otp = db.query(OTP).filter(
        OTP.mobile == request.mobile,
        OTP.otp_type == "forgot_password",
        OTP.is_verified == True
    ).first()
    
    if not otp:
        raise HTTPException(400, "Please verify OTP first")
    
    user = db.query(User).filter(User.mobile == request.mobile).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    user.password = hash_password(request.new_password)
    db.commit()
    
    return {"msg": "Password reset successfully. Please login with your new password."}


@router.post("/forgot-username/request")
def forgot_username_request(request: RequestOTPModel, db: Session = Depends(get_db)):
    """
    Request to recover username
    """
    mobile = request.mobile
    user = db.query(User).filter(User.mobile == mobile).first()
    
    if not user:
        return {"msg": "If mobile exists in our system, credentials will be sent", "otp": None}
    
    otp_code = create_otp(db, "forgot_username", mobile=mobile, user_id=user.id)

    try:
        send_otp_sms(mobile, otp_code, "forgot_username")
    except Exception:
        pass

    return {"msg": "OTP sent to mobile (if configured)", "otp": otp_code}


@router.post("/forgot-username/verify-otp")
def forgot_username_verify_otp(request: VerifyOTPModel, db: Session = Depends(get_db)):
    """
    Verify OTP and send username
    """
    user = db.query(User).filter(User.mobile == request.mobile).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    if not verify_otp(db, request.otp_code, "forgot_username", mobile=request.mobile):
        raise HTTPException(400, "Invalid or expired OTP")
    
    # Return username to user
    return {
        "msg": "Username recovery successful",
        "username": user.username
    }
