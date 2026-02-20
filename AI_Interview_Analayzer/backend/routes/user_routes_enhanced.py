"""
Enhanced User Routes with Profile Management
"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from ..models import User, Interview
from ..dependencies import get_db
from ..auth import verify_password, hash_password
import os
import shutil
from datetime import datetime

router = APIRouter(prefix="/user")


@router.get("/profile/{user_id}")
def get_profile(user_id: int, db: Session = Depends(get_db)):
    """
    Get user profile
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    # Get user interview statistics
    interviews = db.query(Interview).filter(Interview.user_id == user_id).all()
    
    total_interviews = len(interviews)
    avg_score = 0
    best_score = 0
    
    if interviews:
        scores = [i.overall_score for i in interviews if i.overall_score]
        if scores:
            avg_score = sum(scores) / len(scores)
            best_score = max(scores)
    
    return {
        "user_id": user.id,
        "username": user.username,
        "full_name": user.full_name,
        "email": user.email,
        "mobile": user.mobile,
        "age": user.age,
        "gender": user.gender,
        "profile_pic": user.profile_pic,
        "email_verified": user.email_verified,
        "mobile_verified": user.mobile_verified,
        "created_at": user.created_at.isoformat(),
        "statistics": {
            "total_interviews": total_interviews,
            "average_score": round(avg_score, 1),
            "best_score": round(best_score, 1)
        }
    }


@router.put("/profile/{user_id}/update")
def update_profile(
    user_id: int,
    full_name: str = Form(None),
    age: int = Form(None),
    gender: str = Form(None),
    db: Session = Depends(get_db)
):
    """
    Update user profile information
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    # Validate age if provided
    if age and age < 18:
        raise HTTPException(400, "Age must be 18 or above")
    
    if full_name:
        user.full_name = full_name
    if age:
        user.age = age
    if gender:
        user.gender = gender
    
    user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(user)
    
    return {"msg": "Profile updated successfully", "user": {
        "username": user.username,
        "full_name": user.full_name,
        "age": user.age,
        "gender": user.gender
    }}


@router.post("/profile/{user_id}/change-password")
def change_password(
    user_id: int,
    current_password: str = Form(...),
    new_password: str = Form(...),
    confirm_password: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Change user password
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    # Verify current password
    if not verify_password(current_password, user.password):
        raise HTTPException(401, "Current password is incorrect")
    
    # Validate new password
    if len(new_password) < 6:
        raise HTTPException(400, "Password must be at least 6 characters")
    
    # Check passwords match
    if new_password != confirm_password:
        raise HTTPException(400, "Passwords do not match")
    
    # Check if new password is same as old
    if verify_password(new_password, user.password):
        raise HTTPException(400, "New password cannot be the same as current password")
    
    # Update password
    user.password = hash_password(new_password)
    user.updated_at = datetime.utcnow()
    db.commit()
    
    return {"msg": "Password changed successfully"}


@router.post("/profile/{user_id}/upload-picture")
async def upload_profile_picture(
    user_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload profile picture
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    # Validate file type
    allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
    if file.content_type not in allowed_types:
        raise HTTPException(400, "Only image files are allowed (jpeg, png, gif, webp)")
    
    # Validate file size (max 5MB)
    file.file.seek(0, 2)
    file_size = file.file.tell()
    if file_size > 5 * 1024 * 1024:
        raise HTTPException(400, "File size must be less than 5MB")
    
    try:
        # Create profiles directory if it doesn't exist
        profile_pic_dir = "frontend/static/profile_pictures"
        os.makedirs(profile_pic_dir, exist_ok=True)
        
        # Generate filename
        file_ext = os.path.splitext(file.filename)[1]
        filename = f"profile_{user_id}_{datetime.utcnow().timestamp()}{file_ext}"
        filepath = os.path.join(profile_pic_dir, filename)
        
        # Save file
        file.file.seek(0)
        with open(filepath, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        # Update user profile picture
        old_pic = user.profile_pic
        user.profile_pic = f"/static/profile_pictures/{filename}"
        user.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(user)
        
        # Delete old profile picture if it exists and is not default
        if old_pic and old_pic != "default.png" and old_pic.startswith("/static/profile_pictures/"):
            old_path = os.path.join("frontend", old_pic.lstrip("/"))
            if os.path.exists(old_path):
                try:
                    os.remove(old_path)
                except:
                    pass
        
        return {
            "msg": "Profile picture updated successfully",
            "profile_pic": user.profile_pic
        }
    
    except Exception as e:
        raise HTTPException(500, f"Failed to upload profile picture: {str(e)}")


@router.get("/interviews/{user_id}")
def get_user_interviews(user_id: int, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """
    Get user's interview history
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    interviews = db.query(Interview).filter(
        Interview.user_id == user_id
    ).order_by(Interview.created_at.desc()).offset(skip).limit(limit).all()
    
    interview_list = []
    for interview in interviews:
        interview_list.append({
            "id": interview.id,
            "interview_type": interview.interview_type,
            "overall_score": interview.overall_score,
            "wpm": interview.wpm,
            "eye_contact": interview.eye_contact_percentage,
            "filler_count": interview.filler_count,
            "sentiment": interview.sentiment,
            "created_at": interview.created_at.isoformat(),
            "report_available": interview.report_pdf is not None
        })
    
    total = db.query(Interview).filter(Interview.user_id == user_id).count()
    
    return {
        "total": total,
        "interviews": interview_list
    }


@router.get("/interview/{interview_id}")
def get_interview_details(interview_id: int, db: Session = Depends(get_db)):
    """
    Get detailed interview report
    """
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(404, "Interview not found")
    
    # Parse JSON fields
    emotion_data = {}
    ai_feedback = []
    suggestions = []
    
    try:
        import json
        if interview.emotion_timeline:
            emotion_data = json.loads(interview.emotion_timeline) if isinstance(interview.emotion_timeline, str) else interview.emotion_timeline
        if interview.ai_feedback:
            ai_feedback = json.loads(interview.ai_feedback) if isinstance(interview.ai_feedback, str) else interview.ai_feedback
        if interview.suggestions:
            suggestions = json.loads(interview.suggestions) if isinstance(interview.suggestions, str) else interview.suggestions
    except:
        pass
    
    return {
        "id": interview.id,
        "user_id": interview.user_id,
        "interview_type": interview.interview_type,
        "overall_score": interview.overall_score,
        "wpm": interview.wpm,
        "filler_count": interview.filler_count,
        "filler_percentage": interview.filler_percentage,
        "sentiment": interview.sentiment,
        "sentiment_score": interview.sentiment_score,
        "eye_contact_percentage": interview.eye_contact_percentage,
        "emotion_primary": interview.emotion_primary,
        "emotion_distribution": emotion_data,
        "pitch_stability": interview.pitch_stability,
        "pitch_variation": interview.pitch_variation,
        "voice_confidence": interview.voice_confidence,
        "head_movement_score": interview.head_movement_score,
        "posture_score": interview.posture_score,
        "gesture_frequency": interview.gesture_frequency,
        "confidence_score": interview.confidence_score,
        "ai_feedback": ai_feedback,
        "suggestions": suggestions,
        "transcription": interview.transcription[:500] + "..." if interview.transcription and len(interview.transcription) > 500 else interview.transcription,
        "report_url": interview.report_pdf,
        "created_at": interview.created_at.isoformat()
    }


@router.get("/stats/{user_id}")
def get_user_statistics(user_id: int, db: Session = Depends(get_db)):
    """
    Get user's interview statistics and progress
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    interviews = db.query(Interview).filter(Interview.user_id == user_id).all()
    
    if not interviews:
        return {
            "username": user.username,
            "total_interviews": 0,
            "stats": {}
        }
    
    scores = [i.overall_score for i in interviews if i.overall_score]
    wpm_list = [i.wpm for i in interviews if i.wpm]
    filler_list = [i.filler_count for i in interviews if i.filler_count is not None]
    eye_contact_list = [i.eye_contact_percentage for i in interviews if i.eye_contact_percentage]
    
    stats = {
        "total_interviews": len(interviews),
        "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "best_score": round(max(scores), 1) if scores else 0,
        "latest_score": round(scores[-1], 1) if scores else 0,
        "score_trend": "improving" if len(scores) > 1 and scores[-1] > scores[-2] else "declining" if len(scores) > 1 else "new",
        "average_wpm": round(sum(wpm_list) / len(wpm_list), 1) if wpm_list else 0,
        "average_fillers": round(sum(filler_list) / len(filler_list), 1) if filler_list else 0,
        "average_eye_contact": round(sum(eye_contact_list) / len(eye_contact_list), 1) if eye_contact_list else 0,
        "interview_types": {}
    }
    
    # Count by interview type
    for interview in interviews:
        itype = interview.interview_type or "general"
        if itype not in stats["interview_types"]:
            stats["interview_types"][itype] = 0
        stats["interview_types"][itype] += 1
    
    return {
        "username": user.username,
        "stats": stats,
        "last_interview": interviews[-1].created_at.isoformat() if interviews else None
    }
