from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from datetime import datetime, timedelta
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    mobile = Column(String, nullable=True)
    password = Column(String)
    full_name = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    profile_pic = Column(String, default="default.png")
    mobile_verified = Column(Boolean, default=False)
    email_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class OTP(Base):
    __tablename__ = "otps"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    email = Column(String, nullable=True)
    mobile = Column(String, nullable=True)
    otp_code = Column(String)
    otp_type = Column(String)  # 'registration', 'forgot_password', 'forgot_username'
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, default=lambda: datetime.utcnow() + timedelta(minutes=10))

class Interview(Base):
    __tablename__ = "interviews"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    video_filename = Column(String)
    interview_type = Column(String)  # 'software_dev', 'hr', 'mba', 'sales', 'government'
    
    # Basic Metrics
    overall_score = Column(Float, default=0)
    wpm = Column(Float, nullable=True)  # Words per minute
    filler_count = Column(Integer, default=0)
    filler_percentage = Column(Float, default=0)
    
    # Sentiment
    sentiment = Column(String, default="Neutral")  # Positive, Neutral, Negative
    sentiment_score = Column(Float, default=0)
    
    # Eye Contact
    eye_contact_percentage = Column(Float, default=0)
    eye_contact_timeline = Column(Text, nullable=True)  # JSON
    
    # Emotions
    emotion_primary = Column(String, nullable=True)  # Happy, Nervous, Confused, Angry, Neutral
    emotion_timeline = Column(Text, nullable=True)  # JSON
    
    # Voice Analysis
    pitch_stability = Column(Float, nullable=True)
    pitch_variation = Column(Float, nullable=True)
    voice_confidence = Column(Float, nullable=True)
    
    # Body Language
    head_movement_score = Column(Float, default=0)
    posture_score = Column(Float, default=0)
    gesture_frequency = Column(Float, default=0)
    
    # Confidence & AI Feedback
    confidence_score = Column(Float, default=0)
    ai_feedback = Column(Text, nullable=True)  # JSON array
    suggestions = Column(Text, nullable=True)  # JSON array
    
    # Report
    report_pdf = Column(String, nullable=True)
    transcription = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
