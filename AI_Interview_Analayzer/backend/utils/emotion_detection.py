"""
Advanced Emotion Detection using DeepFace
"""
import cv2
import numpy as np
from typing import Dict, List, Tuple
import logging

logging.basicConfig(level=logging.ERROR)

try:
    from deepface import DeepFace
    DEEPFACE_AVAILABLE = True
except ImportError:
    DEEPFACE_AVAILABLE = False
    print("DeepFace not available. Install: pip install deepface")


def detect_emotions(video_path: str) -> Dict:
    """
    Detect emotions throughout the video
    
    Returns:
        {
            'emotion_timeline': [{'frame': 0, 'emotion': 'happy', 'confidence': 0.95}, ...],
            'primary_emotion': 'happy',
            'emotion_distribution': {'happy': 0.4, 'neutral': 0.3, ...},
            'overall_confidence': 0.85
        }
    """
    if not DEEPFACE_AVAILABLE:
        return {
            'emotion_timeline': [],
            'primary_emotion': 'neutral',
            'emotion_distribution': {'neutral': 1.0},
            'overall_confidence': 0.0
        }
    
    try:
        cap = cv2.VideoCapture(video_path)
        emotion_timeline = []
        emotion_counts = {}
        confidences = []
        frame_count = 0
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        # Process every 5th frame to save time
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Process every 5th frame
            if frame_count % 5 != 0:
                continue
            
            try:
                # Detect emotions
                result = DeepFace.analyze(
                    frame,
                    actions=['emotion'],
                    enforce_detection=False,
                    silent=True
                )
                
                if result:
                    emotions = result[0]['emotion'] if isinstance(result, list) else result['emotion']
                    dominant_emotion = max(emotions, key=emotions.get)
                    confidence = emotions[dominant_emotion] / 100
                    
                    emotion_timeline.append({
                        'frame': frame_count,
                        'time_seconds': frame_count / fps if fps > 0 else 0,
                        'emotion': dominant_emotion,
                        'confidence': round(confidence, 2),
                        'all_emotions': {k: round(v/100, 2) for k, v in emotions.items()}
                    })
                    
                    emotion_counts[dominant_emotion] = emotion_counts.get(dominant_emotion, 0) + 1
                    confidences.append(confidence)
            
            except Exception as e:
                # If detection fails for a frame, skip it
                continue
        
        cap.release()
        
        # Calculate aggregates
        total_detections = len(emotion_timeline)
        
        if total_detections == 0:
            return {
                'emotion_timeline': [],
                'primary_emotion': 'neutral',
                'emotion_distribution': {'neutral': 1.0},
                'overall_confidence': 0.0
            }
        
        emotion_distribution = {
            emotion: round(count / total_detections, 2)
            for emotion, count in emotion_counts.items()
        }
        
        primary_emotion = max(emotion_counts, key=emotion_counts.get)
        overall_confidence = round(np.mean(confidences), 2) if confidences else 0.0
        
        return {
            'emotion_timeline': emotion_timeline,
            'primary_emotion': primary_emotion,
            'emotion_distribution': emotion_distribution,
            'overall_confidence': overall_confidence,
            'total_frames_analyzed': total_detections
        }
    
    except Exception as e:
        print(f"Error in emotion detection: {str(e)}")
        return {
            'emotion_timeline': [],
            'primary_emotion': 'neutral',
            'emotion_distribution': {'neutral': 1.0},
            'overall_confidence': 0.0,
            'error': str(e)
        }


def get_emotion_feedback(emotion_timeline: List[Dict], emotion_distribution: Dict) -> str:
    """
    Generate AI feedback based on emotion analysis
    """
    if not emotion_timeline:
        return "Unable to analyze emotions. Please ensure your face is visible throughout the video."
    
    feedback = []
    
    # Analyze emotion distribution
    primary_emotion = max(emotion_distribution, key=emotion_distribution.get)
    primary_percentage = emotion_distribution[primary_emotion] * 100
    
    if primary_emotion == 'happy':
        feedback.append(f"✅ Great enthusiasm! You showed happiness {primary_percentage:.0f}% of the time - showing genuine confidence.")
    elif primary_emotion == 'neutral':
        if primary_percentage > 70:
            feedback.append(f"⚠️ Your expression was quite neutral ({primary_percentage:.0f}%) - try to show more enthusiasm and emotion.")
        else:
            feedback.append(f"✅ Good balance of emotions with {primary_percentage:.0f}% neutral expressions.")
    elif primary_emotion == 'angry':
        feedback.append(f"⚠️ You appeared angry or frustrated {primary_percentage:.0f}% of the time. Try to maintain a calm, professional demeanor.")
    elif primary_emotion == 'sad':
        feedback.append(f"⚠️ Your expression was sad or negative {primary_percentage:.0f}% of the time - project more confidence and positivity.")
    elif primary_emotion == 'fear':
        feedback.append(f"ℹ️ You appeared nervous or uncertain {primary_percentage:.0f}% of the time. Remember, it's normal to feel nervous - try to project confidence.")
    elif primary_emotion == 'surprise':
        feedback.append(f"ℹ️ Your expression showed surprise {primary_percentage:.0f}% of the time. This is normal for certain questions - maintain your composure.")
    
    # Check for nervousness (fear emotion)
    if 'fear' in emotion_distribution and emotion_distribution['fear'] > 0.3:
        feedback.append("💡 Tip: Practice deep breathing before answering questions to reduce nervousness.")
    
    # Check for frowning/angry
    negative_emotions = emotion_distribution.get('angry', 0) + emotion_distribution.get('sad', 0)
    if negative_emotions > 0.2:
        feedback.append("💡 Tip: Maintain a professional and positive demeanor. Smile while speaking - it comes through in your voice too!")
    
    return " | ".join(feedback)
