"""
Domain-Based Interview Scoring Engine
"""
from typing import Dict


# Define interview type requirements and weights
INTERVIEW_PROFILES = {
    "software_dev": {
        "name": "Software Developer Interview",
        "description": "Technical interview focused on problem-solving and analytical thinking",
        "ideal_wpm": (120, 150),
        "ideal_filler_max": 3,
         "weights": {
            "wpm": 0.15,
            "fillers": 0.15,
            "sentiment": 0.10,
            "eye_contact": 0.20,
            "voice_confidence": 0.15,
            "pitch_stability": 0.10,
            "posture": 0.05,
            "emotion": 0.10
        }
    },
    "hr": {
        "name": "HR/Behavioral Interview",
        "description": "Focus on soft skills, communication, and cultural fit",
        "ideal_wpm": (130, 160),
        "ideal_filler_max": 2,
        "weights": {
            "wpm": 0.10,
            "fillers": 0.10,
            "sentiment": 0.20,
            "eye_contact": 0.20,
            "voice_confidence": 0.15,
            "pitch_stability": 0.10,
            "posture": 0.10,
            "emotion": 0.05
        }
    },
    "mba": {
        "name": "MBA Interview",
        "description": "Leadership, strategic thinking, and communication skills",
        "ideal_wpm": (110, 140),
        "ideal_filler_max": 2,
        "weights": {
            "wpm": 0.15,
            "fillers": 0.15,
            "sentiment": 0.15,
            "eye_contact": 0.15,
            "voice_confidence": 0.20,
            "pitch_stability": 0.10,
            "posture": 0.05,
            "emotion": 0.05
        }
    },
    "sales": {
        "name": "Sales Interview",
        "description": "Persuasion, enthusiasm, and rapport-building skills",
        "ideal_wpm": (140, 170),
        "ideal_filler_max": 3,
        "weights": {
            "wpm": 0.10,
            "fillers": 0.10,
            "sentiment": 0.20,
            "eye_contact": 0.15,
            "voice_confidence": 0.20,
            "pitch_stability": 0.10,
            "posture": 0.10,
            "emotion": 0.05
        }
    },
    "government": {
        "name": "Government Job Interview",
        "description": "Professionalism, clarity, and composure under pressure",
        "ideal_wpm": (100, 130),
        "ideal_filler_max": 1,
        "weights": {
            "wpm": 0.15,
            "fillers": 0.20,
            "sentiment": 0.10,
            "eye_contact": 0.20,
            "voice_confidence": 0.15,
            "pitch_stability": 0.10,
            "posture": 0.05,
            "emotion": 0.05
        }
    }
}


def get_interview_profile(interview_type: str) -> Dict:
    """Get interview profile for the given type"""
    return INTERVIEW_PROFILES.get(interview_type, INTERVIEW_PROFILES["software_dev"])


def calculate_wpm_score(wpm: float, interview_type: str) -> float:
    """
    Calculate WPM score based on interview type
    Returns 0-100
    """
    profile = get_interview_profile(interview_type)
    min_wpm, max_wpm = profile["ideal_wpm"]
    
    if wpm < min_wpm - 20:
        score = wpm / min_wpm * 50
    elif wpm < min_wpm:
        score = 50 + (wpm - (min_wpm - 20)) / 20 * 25
    elif wpm <= max_wpm:
        score = 100
    elif wpm <= max_wpm + 20:
        score = 100 - (wpm - max_wpm) / 20 * 25
    else:
        score = max(0, 75 - (wpm - (max_wpm + 20)) / 30 * 50)
    
    return min(100, max(0, score))


def calculate_filler_score(filler_count: int, interview_type: str) -> float:
    """
    Calculate filler words score
    Returns 0-100
    """
    profile = get_interview_profile(interview_type)
    ideal_max = profile["ideal_filler_max"]
    
    if filler_count <= ideal_max:
        score = 100
    elif filler_count <= ideal_max + 3:
        score = 100 - (filler_count - ideal_max) / 3 * 30
    elif filler_count <= ideal_max + 8:
        score = 70 - (filler_count - (ideal_max + 3)) / 5 * 50
    else:
        score = max(0, 20 - (filler_count - (ideal_max + 8)) / 5 * 20)
    
    return min(100, max(0, score))


def calculate_sentiment_score(sentiment: float) -> float:
    """
    Calculate sentiment score (-1 to 1 → 0 to 100)
    Positive sentiment is good
    """
    # Sentiment: -1 = very negative, 0 = neutral, 1 = very positive
    # Convert to score: 
    # -1 → 20, 0 → 60, 1 → 100
    
    if sentiment < 0:
        score = 60 + (sentiment * 40)  # -1 → 20, 0 → 60
    else:
        score = 60 + (sentiment * 40)  # 0 → 60, 1 → 100
    
    return min(100, max(0, score))


def calculate_eye_contact_score(eye_contact: float) -> float:
    """
    Calculate eye contact score (0-100 → 0-100)
    """
    if eye_contact >= 70:
        return 100
    elif eye_contact >= 50:
        return 70 + (eye_contact - 50) / 20 * 30
    elif eye_contact >= 30:
        return 40 + (eye_contact - 30) / 20 * 30
    else:
        return max(0, eye_contact / 30 * 40)


def calculate_voice_confidence_score(voice_confidence: float) -> float:
    """
    Calculate voice confidence score (0-1 → 0-100)
    """
    return voice_confidence * 100


def calculate_pitch_stability_score(pitch_stability: float) -> float:
    """
    Calculate pitch stability score (0-1 → 0-100)
    """
    return pitch_stability * 100


def calculate_posture_score(posture: float) -> float:
    """
    Calculate posture score (0-1 → 0-100)
    """
    return posture * 100


def calculate_emotion_score(primary_emotion: str, emotion_distribution: Dict) -> float:
    """
    Calculate emotion score based on emotional state
    """
    emotion_scores = {
        "happy": 95,
        "neutral": 70,
        "sad": 30,
        "angry": 20,
        "fear": 40,
        "disgust": 25,
        "surprise": 60
    }
    
    base_score = emotion_scores.get(primary_emotion, 60)
    
    # Adjust based on distribution confidence
    happiness_percentage = emotion_distribution.get("happy", 0)
    sadness_percentage = emotion_distribution.get("sad", 0) + emotion_distribution.get("angry", 0)
    
    if happiness_percentage > 0.4:
        bonus = 10
    elif sadness_percentage > 0.3:
        bonus = -15
    else:
        bonus = 0
    
    return min(100, max(0, base_score + bonus))


def calculate_overall_score(
    metrics: Dict,
    interview_type: str = "software_dev"
) -> Dict:
    """
    Calculate overall interview score based on all metrics and interview type
    
    Args:
        metrics: Dict with keys: wpm, filler_count, sentiment, eye_contact, 
                 voice_confidence, pitch_stability, posture_score,
                 primary_emotion, emotion_distribution
        interview_type: Type of interview
    
    Returns:
        {
            'overall_score': 85.5,
            'component_scores': {...},
            'analysis': "Strong interview with...",
            'recommendations': [...]
        }
    """
    profile = get_interview_profile(interview_type)
    weights = profile["weights"]
    
    # Calculate component scores
    component_scores = {
        "wpm": calculate_wpm_score(metrics.get("wpm", 130), interview_type),
        "fillers": calculate_filler_score(metrics.get("filler_count", 5), interview_type),
        "sentiment": calculate_sentiment_score(metrics.get("sentiment", 0.0)),
        "eye_contact": calculate_eye_contact_score(metrics.get("eye_contact", 50)),
        "voice_confidence": calculate_voice_confidence_score(metrics.get("voice_confidence", 0.7)),
        "pitch_stability": calculate_pitch_stability_score(metrics.get("pitch_stability", 0.7)),
        "posture": calculate_posture_score(metrics.get("posture_score", 0.8)),
    }
    
    # Emotion score
    if metrics.get("primary_emotion") and metrics.get("emotion_distribution"):
        component_scores["emotion"] = calculate_emotion_score(
            metrics["primary_emotion"],
            metrics["emotion_distribution"]
        )
    else:
        component_scores["emotion"] = 60
    
    # Calculate weighted overall score
    overall_score = sum(
        component_scores.get(key, 50) * weight
        for key, weight in weights.items()
    )
    
    # Generate analysis and recommendations
    analysis, recommendations = generate_analysis_and_recommendations(
        component_scores,
        metrics,
        interview_type
    )
    
    return {
        "overall_score": round(min(100, max(0, overall_score)), 1),
        "component_scores": {k: round(v, 1) for k, v in component_scores.items()},
        "interview_type": interview_type,
        "interview_name": profile["name"],
        "analysis": analysis,
        "recommendations": recommendations
    }


def generate_analysis_and_recommendations(
    component_scores: Dict,
    metrics: Dict,
    interview_type: str
) -> tuple:
    """Generate analysis text and recommendations"""
    
    analysis_parts = []
    recommendations = []
    profile = get_interview_profile(interview_type)
    
    # Overall assessment
    overall = sum(component_scores.values()) / len(component_scores)
    if overall >= 85:
        analysis_parts.append("Excellent interview performance!")
    elif overall >= 70:
        analysis_parts.append("Good interview performance with room for improvement.")
    elif overall >= 55:
        analysis_parts.append("Moderate performance. Focus on the areas below for improvement.")
    else:
        analysis_parts.append("Interview needs significant improvement. Work on the recommendations below.")
    
    # Component-specific feedback
    if component_scores["wpm"] < 70:
        recommendations.append(f"🎤 Speaking pace: Try to speak between {profile['ideal_wpm'][0]}-{profile['ideal_wpm'][1]} words per minute.")
    
    if component_scores["fillers"] < 70:
        recommendations.append(f"🗣️ Filler words: Reduce 'um', 'uh', 'like' - aim for less than {profile['ideal_filler_max']} per minute.")
    
    if component_scores["sentiment"] < 70:
        recommendations.append("😊 Sentiment: Project more positivity and enthusiasm in your responses.")
    
    if component_scores["eye_contact"] < 70:
        recommendations.append("👀 Eye contact: Look at the camera at least 70% of the time.")
    
    if component_scores["voice_confidence"] < 70:
        recommendations.append("💪 Voice confidence: Speak with authority, avoid filler words, and maintain steady volume.")
    
    if component_scores["pitch_stability"] < 70:
        recommendations.append("🎵 Pitch stability: Vary your tone naturally to avoid sounding monotone.")
    
    if component_scores["posture"] < 70:
        recommendations.append("📍 Posture: Sit upright, look professional, avoid slouching.")
    
    if component_scores.get("emotion", 60) < 60:
        recommendations.append("😐 Emotions: Show more positive emotions like happiness or engagement.")
    
    if not recommendations:
        recommendations.append("✅ Keep up the excellent work! You're ready for your interview.")
    
    analysis = " ".join(analysis_parts)
    
    return analysis, recommendations
