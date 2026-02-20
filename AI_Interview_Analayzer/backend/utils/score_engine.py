# backend/utils/score_engine.py

def calculate_score(wpm, fillers, sentiment, eye_contact, pitch_var):
    
    score = 0
    
    if 120 <= wpm <= 160:
        score += 20
    if fillers < 5:
        score += 20
    if sentiment > 0:
        score += 15
    if eye_contact > 70:
        score += 25
    if pitch_var > 20:
        score += 20
        
    return score
