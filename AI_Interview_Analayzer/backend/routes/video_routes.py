from fastapi import APIRouter, UploadFile, File, HTTPException
from ..utils.video_processor import extract_audio
from ..utils.eye_contact import calculate_eye_contact
from ..utils.voice_analysis import analyze_voice
from ..utils.nlp_analysis import analyze_text
from ..utils.score_engine import calculate_score
from ..utils.pdf_report import generate_pdf
import shutil

router = APIRouter(prefix="/video")

@router.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    import os
    
    # Create upload directory if it doesn't exist
    upload_dir = "frontend/static/uploads"
    os.makedirs(upload_dir, exist_ok=True)
    
    # Validate file type
    if not file.filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
        raise HTTPException(400, "Only video files are allowed (.mp4, .avi, .mov, .mkv)")
    
    path = f"{upload_dir}/{file.filename}"
    try:
        with open(path, "wb") as f:
            shutil.copyfileobj(file.file, f)
    except Exception as e:
        raise HTTPException(500, f"Failed to upload file: {str(e)}")

    try:
        import os
        file_ext = os.path.splitext(path)[0]
        audio = f"{file_ext}.wav"
        extract_audio(path, audio)

        text, wpm, fillers, sentiment = analyze_text(audio)
        eye = calculate_eye_contact(path)
        pitch = analyze_voice(audio)

        score = calculate_score(wpm, fillers, sentiment, eye, pitch)

        pdf_path = path.replace(".mp4", ".pdf")
        generate_pdf(pdf_path, {
            "score": score,
            "wpm": wpm,
            "eye_contact": eye
        })

        return {
            "success": True,
            "score": score,
            "wpm": wpm,
            "fillers": fillers,
            "sentiment": round(float(sentiment), 2),
            "eye_contact": eye,
            "pitch_variation": pitch,
            "report": pdf_path
        }
    except Exception as e:
        raise HTTPException(500, f"Analysis failed: {str(e)}")
