"""
AI Feedback and Suggestions Generator
"""
from typing import List, Dict


def generate_feedback(fillers, wpm, eye_contact):
    """Legacy feedback function for backwards compatibility"""
    feedback = []

    if fillers > 5:
        feedback.append("Try pausing instead of using filler words.")
    if wpm > 180:
        feedback.append("Slow down slightly for better clarity.")
    if eye_contact < 60:
        feedback.append("Maintain eye contact with the camera.")

    return feedback


def generate_ai_suggestions(
    overall_score: float,
    wpm: float,
    filler_count: int,
    eye_contact: float,
    sentiment: str,
    emotion: str,
    voice_confidence: float,
    pitch_stability: float,
    posture_score: float
) -> List[str]:
    """
    Generate personalized AI suggestions based on analysis results
    """
    suggestions = []
    
    # Speaking Rate Suggestions
    if wpm < 100:
        suggestions.append("🎤 Speak faster: Your speaking pace is too slow. Aim for 120-150 words per minute to keep the interviewer engaged.")
    elif wpm > 200:
        suggestions.append("🎤 Slow down: You're speaking too fast. Interviewers appreciate clear, measured responses. Aim for 120-150 words per minute.")
    else:
        suggestions.append("✅ Your speaking pace is good - you maintain a professional and engaging tempo.")
    
    # Filler Words Suggestions
    if filler_count > 10:
        suggestions.append("🗣️ Reduce filler words significantly. Try these techniques: Pause instead of saying 'um', take a deep breath to collect your thoughts, practice your responses.")
    elif filler_count > 5:
        suggestions.append("🗣️ You use some filler words. Try replacing 'um', 'uh', 'like' with thoughtful pauses instead.")
    else:
        suggestions.append("✅ Excellent! You minimize filler words - this projects confidence.")
    
    # Eye Contact Suggestions
    if eye_contact < 50:
        suggestions.append("👀 Improve eye contact: You maintained eye contact less than 50% of the time. Practice looking directly at the camera. Aim for 70-80%.")
    elif eye_contact < 70:
        suggestions.append("👀 Increase eye contact slightly. Try to maintain eye contact with the camera 70%+ of the time. This shows confidence.")
    else:
        suggestions.append("✅ Excellent eye contact! You maintained strong visual connection throughout.")
    
    # Sentiment Suggestions
    if sentiment == "Negative":
        suggestions.append("😊 Project more positivity. Use optimistic language, smile while speaking, and express enthusiasm.")
    elif sentiment == "Neutral":
        suggestions.append("😊 Add more positive sentiment. Show genuine interest and enthusiasm about the role.")
    else:
        suggestions.append("✅ Great! Your positive sentiment comes through - interviewers respond well to enthusiasm.")
    
    # Emotion Suggestions
    if emotion in ["angry", "sad", "fear"]:
        suggestions.append(f"😐 You appeared {emotion}. Project calmness and confidence. Take a breath, smile, and remember your preparation.")
    elif emotion == "neutral":
        suggestions.append("😐 Show more emotion! Express your passion for the role. Genuine engagement helps connections.")
    elif emotion == "happy":
        suggestions.append("✅ Perfect! Your happiness and enthusiasm create a positive impression.")
    
    # Voice Confidence Suggestions
    if voice_confidence < 0.6:
        suggestions.append("💪 Strengthen voice confidence: Speak from diaphragm, maintain steady volume, articulate clearly, practice power poses.")
    elif voice_confidence < 0.8:
        suggestions.append("💪 Your voice is reasonably confident. Work on consistency to strengthen it further.")
    else:
        suggestions.append("✅ Your voice projects strong confidence and authority - excellent delivery!")
    
    # Pitch Stability Suggestions
    if pitch_stability < 0.5:
        suggestions.append("🎵 Your voice sounds monotone. Practice varying pitch naturally, use intonation for emphasis, warm up before interviews.")
    elif pitch_stability < 0.7:
        suggestions.append("🎵 Your pitch could be more stable. Vary your intonation naturally to sound more engaging.")
    else:
        suggestions.append("✅ Your pitch is stable and melodic - you sound professional and engaging.")
    
    # Posture Suggestions
    if posture_score < 0.6:
        suggestions.append("📍 Improve posture: Sit upright with shoulders back, keep head level, avoid slouching, position camera at eye level.")
    elif posture_score < 0.8:
        suggestions.append("📍 Your posture is generally good. Stand straighter for maximum professional impact.")
    else:
        suggestions.append("✅ Excellent posture! You maintain a professional, confident appearance.")
    
    # Overall Performance Suggestions
    if overall_score >= 85:
        suggestions.append("🎯 Outstanding! You're well-prepared. Focus on consistency in your actual interview.")
    elif overall_score >= 70:
        suggestions.append("🎯 Good performance! Address the suggestions below to improve further.")
    elif overall_score >= 55:
        suggestions.append("🎯 Decent start. Focus on key suggestions and practice again.")
    else:
        suggestions.append("🎯 There's room for improvement. Practice with these suggestions - you'll get better!")
    
    # Practice Tip
    suggestions.append("💡 Pro Tip: Practice 2-3 more times focusing on these suggestions. Each practice improves your confidence!")
    
    return suggestions


def generate_domain_specific_suggestions(
    interview_type: str,
    recommendations: List[str]
) -> List[str]:
    """
    Generate domain-specific suggestions based on interview type
    """
    type_specific = {
        "software_dev": [
            "💻 Technical interviews appreciate clear thinking. Structure your thoughts before answering.",
            "💻 Explain your thought process. Interviewers want to understand HOW you solve problems.",
            "💻 Use specific examples from projects. Quantify your impact with metrics."
        ],
        "hr": [
            "🤝 HR values soft skills. Emphasize teamwork, communication, and leadership.",
            "🤝 Use the STAR method (Situation, Task, Action, Result) for questions.",
            "🤝 Show cultural fit. Research company values and demonstrate alignment."
        ],
        "mba": [
            "📚 Business acumen matters. Reference data and strategic thinking.",
            "📚 Show leadership vision. Approach challenges from a business perspective.",
            "📚 Prepare examples of innovation, decision-making, and impact created."
        ],
        "sales": [
            "📈 Energy is essential. Maintain high enthusiasm throughout.",
            "📈 Tell compelling stories. Show your persuasion and closing abilities.",
            "📈 Show genuine interest. Interviewers want passionate salespeople."
        ],
        "government": [
            "🏛️ Professionalism is paramount. Use formal language and composed demeanor.",
            "🏛️ Focus on integrity, reliability, and public service commitment.",
            "🏛️ Prepare examples of problem-solving and policy knowledge."
        ]
    }
    
    domain_suggestions = type_specific.get(interview_type, [])
    return recommendations + domain_suggestions
