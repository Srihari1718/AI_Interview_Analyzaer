"""
OTP Generation and Management Service
"""
import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from ..models import OTP, User


def generate_otp(length: int = 6) -> str:
    """Generate a random 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=length))


def create_otp(
    db: Session,
    otp_type: str,
    email: str = None,
    mobile: str = None,
    user_id: int = None
) -> str:
    """
    Create and store OTP in database
    
    Args:
        db: Database session
        otp_type: 'registration', 'forgot_password', 'forgot_username'
        email: User email
        mobile: User mobile
        user_id: User ID (optional)
    
    Returns:
        OTP code
    """
    otp_code = generate_otp()
    
    # Delete any existing OTP for this contact
    if email:
        db.query(OTP).filter(
            OTP.email == email,
            OTP.otp_type == otp_type
        ).delete()
    
    if mobile:
        db.query(OTP).filter(
            OTP.mobile == mobile,
            OTP.otp_type == otp_type
        ).delete()
    
    otp = OTP(
        user_id=user_id,
        email=email,
        mobile=mobile,
        otp_code=otp_code,
        otp_type=otp_type,
        is_verified=False
    )
    
    db.add(otp)
    db.commit()
    db.refresh(otp)
    
    return otp_code


def verify_otp(
    db: Session,
    otp_code: str,
    otp_type: str,
    email: str = None,
    mobile: str = None
) -> bool:
    """
    Verify OTP
    
    Returns:
        True if OTP is valid, False otherwise
    """
    query = db.query(OTP).filter(
        OTP.otp_code == otp_code,
        OTP.otp_type == otp_type,
        OTP.is_verified == False,
        OTP.expires_at > datetime.utcnow()
    )
    
    # Apply filters based on what's provided
    if email:
        query = query.filter(OTP.email == email)
    elif mobile:
        query = query.filter(OTP.mobile == mobile)
    else:
        return False
    
    otp = query.first()
    
    if otp:
        otp.is_verified = True
        db.commit()
        return True
    
    return False


def get_valid_otp(
    db: Session,
    otp_type: str,
    email: str = None,
    mobile: str = None
) -> OTP:
    """Get a valid, unexpired OTP"""
    query = db.query(OTP).filter(
        OTP.otp_type == otp_type,
        OTP.is_verified == False,
        OTP.expires_at > datetime.utcnow()
    )
    
    # Apply filters based on what's provided
    if email:
        query = query.filter(OTP.email == email)
    elif mobile:
        query = query.filter(OTP.mobile == mobile)
    else:
        return None
    
    return query.first()


def cleanup_expired_otps(db: Session):
    """Delete expired OTPs"""
    db.query(OTP).filter(OTP.expires_at < datetime.utcnow()).delete()
    db.commit()
