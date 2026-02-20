"""
Enhanced Video Analysis Routes with All Advanced Features
"""
import json
from fastapi import APIRouter, UploadFile, File, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from ..models import Interview, User
from ..dependencies import get_db
from ..utils.video_processor import extract_audio, extract_frames
from ..utils.eye_contact import calculate_eye_contact
from ..utils.advanced_voice_analysis import analyze_advanced_voice, get_voice_feedback
from ..utils.nlp_analysis import analyze_text
from ..utils.emotion_detection import detect_emotions, get_emotion_feedback
from ..utils.body_language_detection import calculate_body_language, get_body_language_feedback
from ..utils.domain_scoring_engine import calculate_overall_score
from ..utils.professional_report_generator import generate_professional_report
from ..utils.ai_feedback import generate_ai_suggestions
import shutil
import os
from datetime import datetime

router = APIRouter(prefix="/video")


@router.post("/analyze")
async def analyze_video_comprehensive(
    user_id: int = Form(...),
    interview_type: str = Form("software_dev"),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Comprehensive video analysis with all advanced features
    
    Args:
        user_id: User ID
        interview_type: 'software_dev', 'hr', 'mba', 'sales', 'government'
        file: Video file
    
    Returns:
        Complete analysis with scores, feedback, and report
    """
    
    # Validate user
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    
    # Validate file type
    if not file.filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv')):
        raise HTTPException(400, "Only video files are allowed (.mp4, .avi, .mov, .mkv, .flv, .wmv)")
    
    # Create upload directory
    upload_dir = "frontend/static/uploads"
    os.makedirs(upload_dir, exist_ok=True)
    
    # Save video
    file_timestamp = datetime.utcnow().timestamp()
    video_filename = f"interview_{user_id}_{file_timestamp}.mp4"
    video_path = os.path.join(upload_dir, video_filename)
    
    try:
        with open(video_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
    except Exception as e:
        raise HTTPException(500, f"Failed to upload video: {str(e)}")
    
    # Create interview record
    interview = Interview(
        user_id=user_id,
        video_filename=video_filename,
        interview_type=interview_type
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)
    
    analysis_results = {
        "interview_id": interview.id,
        "processing_status": "processing",
        "errors": [],
        "warnings": []
    }
    
    try:
        # Step 1: Extract audio
        try:
            audio_path = os.path.splitext(video_path)[0] + ".wav"
            extract_audio(video_path, audio_path)
            analysis_results["audio_extraction"] = "completed"
        except Exception as e:
            analysis_results["errors"].append(f"Audio extraction failed: {str(e)}")
            audio_path = None
        
        # Step 2: Speech-to-Text and NLP Analysis
        transcription = ""
        wpm = 0
        filler_count = 0
        sentiment = 0
        filler_percentage = 0
        
        if audio_path:
            try:
                transcription, wpm, filler_count, sentiment = analyze_text(audio_path)
                # Estimate filler percentage (assuming 130 wpm average)
                filler_percentage = (filler_count / max(1, int(wpm / 2))) * 100
                analysis_results["nlp_analysis"] = {
                    "transcription": transcription[:200] + "..." if len(transcription) > 200 else transcription,
                    "wpm": wpm,
                    "filler_count": filler_count,
                    "filler_percentage": round(filler_percentage, 2),
                    "sentiment": round(sentiment, 2)
                }
            except Exception as e:
                analysis_results["warnings"].append(f"NLP analysis failed: {str(e)}")
        
        # Step 3: Advanced Voice Analysis
        voice_analysis = {}
        if audio_path:
            try:
                voice_analysis = analyze_advanced_voice(audio_path)
                analysis_results["voice_analysis"] = {k: v for k, v in voice_analysis.items() if k != "error"}
            except Exception as e:
                analysis_results["warnings"].append(f"Voice analysis failed: {str(e)}")
        
        # Step 4: Eye Contact Detection
        eye_contact = 0
        try:
            eye_contact = calculate_eye_contact(video_path)
            analysis_results["eye_contact"] = {"percentage": eye_contact}
        except Exception as e:
            analysis_results["warnings"].append(f"Eye contact detection failed: {str(e)}")
        
        # Step 5: Emotion Detection
        emotion_data = {}
        primary_emotion = "neutral"
        emotion_distribution = {}
        
        try:
            emotion_data = detect_emotions(video_path)
            primary_emotion = emotion_data.get("primary_emotion", "neutral")
            emotion_distribution = emotion_data.get("emotion_distribution", {})
            analysis_results["emotion_analysis"] = {
                "primary_emotion": primary_emotion,
                "distribution": emotion_distribution,
                "confidence": emotion_data.get("overall_confidence", 0)
            }
        except Exception as e:
            analysis_results["warnings"].append(f"Emotion detection failed: {str(e)}")
        
        # Step 6: Body Language Detection
        body_language = {}
        try:
            body_language = calculate_body_language(video_path)
            analysis_results["body_language"] = {k: v for k, v in body_language.items() if k != "error"}
        except Exception as e:
            analysis_results["warnings"].append(f"Body language detection failed: {str(e)}")
        
        # Step 7: Domain-Based Scoring
        metrics_for_scoring = {
            "wpm": wpm,
            "filler_count": filler_count,
            "sentiment": sentiment,
            "eye_contact": eye_contact,
            "voice_confidence": voice_analysis.get("voice_confidence", 0.7),
            "pitch_stability": voice_analysis.get("pitch_stability_score", 0.7),
            "posture_score": body_language.get("posture_score", 0.7),
            "primary_emotion": primary_emotion,
            "emotion_distribution": emotion_distribution
        }
        
        score_result = calculate_overall_score(metrics_for_scoring, interview_type)
        overall_score = score_result["overall_score"]
        component_scores = score_result["component_scores"]
        recommendations = score_result["recommendations"]
        analysis_text = score_result["analysis"]
        
        analysis_results["scoring"] = {
            "overall_score": overall_score,
            "component_scores": component_scores,
            "analysis": analysis_text,
            "recommendations": recommendations
        }
        
        # Step 8: Generate AI Feedback & Suggestions
        ai_feedback_list = []
        
        try:
            # Combine all feedback
            if audio_path:
                voice_feedback = get_voice_feedback(voice_analysis)
                if voice_feedback:
                    ai_feedback_list.append(voice_feedback)
            
            body_feedback = get_body_language_feedback(body_language)
            if body_feedback:
                ai_feedback_list.append(body_feedback)
            
            emotion_feedback = get_emotion_feedback(emotion_data.get("emotion_timeline", []), emotion_distribution)
            if emotion_feedback:
                ai_feedback_list.append(emotion_feedback)
            
            analysis_results["ai_feedback"] = ai_feedback_list
        except Exception as e:
            analysis_results["warnings"].append(f"AI feedback generation failed: {str(e)}")
        
        # Update interview record with all data
        interview.overall_score = overall_score
        interview.wpm = wpm
        interview.filler_count = filler_count
        interview.filler_percentage = filler_percentage
        interview.sentiment = "Positive" if sentiment > 0.3 else "Negative" if sentiment < -0.3 else "Neutral"
        interview.sentiment_score = sentiment
        interview.eye_contact_percentage = eye_contact
        interview.emotion_primary = primary_emotion
        interview.emotion_timeline = json.dumps(emotion_data.get("emotion_timeline", []))
        interview.emotion_distribution = json.dumps(emotion_distribution)
        interview.pitch_stability = voice_analysis.get("pitch_stability_score", 0)
        interview.pitch_variation = voice_analysis.get("pitch_variation", 0)
        interview.voice_confidence = voice_analysis.get("voice_confidence", 0)
        interview.head_movement_score = body_language.get("head_movement_score", 0)
        interview.posture_score = body_language.get("posture_score", 0)
        interview.gesture_frequency = body_language.get("gesture_frequency", 0)
        interview.confidence_score = overall_score
        interview.ai_feedback = json.dumps(ai_feedback_list)
        interview.suggestions = json.dumps(recommendations)
        interview.transcription = transcription
        
        # Step 9: Generate Professional PDF Report
        pdf_filename = f"report_{user_id}_{file_timestamp}.pdf"
        pdf_path = os.path.join(upload_dir, pdf_filename)
        
        try:
            report_data = {
                "overall_score": overall_score,
                "component_scores": component_scores,
                "analysis": analysis_text,
                "recommendations": recommendations,
                "wpm": wpm,
                "filler_count": filler_count,
                "eye_contact": eye_contact,
                "sentiment": interview.sentiment,
                "voice_confidence": voice_analysis.get("voice_confidence", 0),
                "pitch_stability": voice_analysis.get("pitch_stability_score", 0),
                "posture_score": body_language.get("posture_score", 0),
                "primary_emotion": primary_emotion,
                "emotion_distribution": emotion_distribution,
                "interview_type": interview_type.replace('_', ' ').title()
            }
            
            user_data = {
                "username": user.username,
                "email": user.email
            }
            
            if generate_professional_report(user_data, report_data, pdf_path):
                interview.report_pdf = f"/static/uploads/{pdf_filename}"
                analysis_results["report_generated"] = True
                analysis_results["report_url"] = interview.report_pdf
            else:
                analysis_results["warnings"].append("PDF report generation failed")
                analysis_results["report_generated"] = False
        except Exception as e:
            analysis_results["warnings"].append(f"PDF generation error: {str(e)}")
            analysis_results["report_generated"] = False
        
        db.commit()
        
        analysis_results = {
            "interview_id": interview.id,
            "success": True,
            "overall_score": overall_score,
            "wpm": wpm,
            "filler_count": filler_count,
            "eye_contact_percentage": eye_contact,
            "sentiment": interview.sentiment,
            "emotion": primary_emotion,
            "voice_confidence": voice_analysis.get("voice_confidence", 0),
            "pitch_stability": voice_analysis.get("pitch_stability_score", 0),
            "posture_score": body_language.get("posture_score", 0),
            "component_scores": component_scores,
            "recommendations": recommendations,
            "ai_feedback": ai_feedback_list,
            "report_url": interview.report_pdf,
            "detailed_analysis": analysis_results
        }
        
        return analysis_results
    
    except Exception as e:
        interview.overall_score = 0  # Mark as failed analysis
        db.commit()
        raise HTTPException(500, f"Analysis failed: {str(e)}")


@router.get("/analyze/status/{interview_id}")
def get_analysis_status(interview_id: int, db: Session = Depends(get_db)):
    """
    Get analysis status of an interview
    """
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(404, "Interview not found")
    
    return {
        "interview_id": interview.id,
        "overall_score": interview.overall_score,
        "report_available": interview.report_pdf is not None,
        "created_at": interview.created_at.isoformat()
    }
