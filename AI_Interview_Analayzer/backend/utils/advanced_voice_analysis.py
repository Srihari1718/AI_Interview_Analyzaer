"""
Advanced Voice Analysis with Pitch, Tone, and Stability Analysis
"""
import librosa
import numpy as np
from typing import Dict, List
import logging

logging.basicConfig(level=logging.ERROR)


def analyze_advanced_voice(audio_path: str) -> Dict:
    """
    Advanced voice analysis including pitch stability, tone, and confidence
    
    Returns:
        {
            'average_pitch': 120.5,  # Hz
            'pitch_variation': 45.2,  # Standard deviation
            'pitch_stability_score': 0.75,  # 0-1
            'speaking_rate': 140,  # words per minute
            'speech_rate_consistency': 0.82,  # 0-1
            'silence_percentage': 12.5,
            'mono tone_score': 0.3,  # 0-1, how monotone (lower is better)
            'voice_confidence': 0.85,  # 0-1
            'pitch_timeline': [120, 125, 115, ...],
            'feedback': "..."
        }
    """
    try:
        # Load audio
        y, sr = librosa.load(audio_path)
        
        # Calculate duration
        duration_seconds = librosa.get_duration(y=y, sr=sr)
        
        # --- PITCH ANALYSIS ---
        # Extract fundamental frequency using piptrack
        S = librosa.stft(y)
        D = np.abs(S)
        
        # Use piptrack for more accurate pitch detection
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        
        # Extract pitch values where confidence is high
        pitch_values = []
        for t in range(pitches.shape[1]):
            index = np.argmax(magnitudes[:, t])
            pitch = pitches[index, t]
            if pitch > 0:  # Only valid pitch values
                pitch_values.append(pitch)
        
        if len(pitch_values) > 0:
            pitch_values = np.array(pitch_values)
            average_pitch = np.mean(pitch_values)
            pitch_variation = np.std(pitch_values)
            pitch_min = np.min(pitch_values)
            pitch_max = np.max(pitch_values)
            pitch_range = pitch_max - pitch_min
        else:
            average_pitch = 0
            pitch_variation = 0
            pitch_min = 0
            pitch_max = 0
            pitch_range = 0
        
        # --- MONOTONE DETECTION ---
        # Monotone = low pitch variation relative to average
        if average_pitch > 0:
            coefficient_of_variation = (pitch_variation / average_pitch) * 100
            # If CV < 10%, very monotone. If CV > 20%, good variation
            monotone_score = max(0, min(1, (10 - coefficient_of_variation) / 20))
        else:
            monotone_score = 0.5
        
        # --- SPEECH RATE CONSISTENCY ---
        # Use onset strength for speech activity
        onset_env = librosa.onset.onset_strength(y=y, sr=sr)
        times = np.arange(len(onset_env)) * sr / len(onset_env)
        
        # Detect silent frames (low energy)
        S_db = librosa.power_to_db(D, ref=np.max)
        energy = np.mean(S_db, axis=0)
        
        # Threshold for silence
        silence_threshold = np.percentile(energy, 20)
        silent_frames = np.sum(energy < silence_threshold)
        total_frames = len(energy)
        silence_percentage = (silent_frames / total_frames) * 100 if total_frames > 0 else 0
        
        # Speech rate consistency (more consistent if less silence variability)
        speech_rate_consistency = max(0, 1 - (silence_percentage / 100))
        
        # --- VOICE CONFIDENCE SCORE ---
        # Based on:
        # 1. Pitch stability (good if variation isn't too high or too low)
        # 2. Speech consistency
        # 3. Low silence percentage (more speech = more confident)
        # 4. Good pitch range
        
        stability_component = 1 - min(1, (pitch_variation / 50))  # Normalize by typical variation
        consistency_component = speech_rate_consistency
        speech_component = max(0, 1 - (silence_percentage / 50))  # 50% silence = 0.5 confidence
        range_component = min(1, pitch_range / 200)  # Good if range > 200 Hz
        
        voice_confidence = (
            stability_component * 0.3 +
            consistency_component * 0.3 +
            speech_component * 0.2 +
            range_component * 0.2
        )
        
        # --- PITCH STABILITY SCORE ---
        # Good pitch stability = variation in a reasonable range (not too high, not too low)
        if coefficient_of_variation < 5:
            pitch_stability = 0.5  # Too monotone
        elif coefficient_of_variation > 30:
            pitch_stability = 0.5  # Too unstable
        else:
            pitch_stability = 0.9  # Good range
        
        # Adjust based on absolute values
        pitch_stability = min(1, max(0, pitch_stability * (1 - monotone_score * 0.3)))
        
        return {
            'average_pitch': round(average_pitch, 2),
            'pitch_variation': round(pitch_variation, 2),
            'pitch_range': round(pitch_range, 2),
            'pitch_min': round(pitch_min, 2),
            'pitch_max': round(pitch_max, 2),
            'pitch_stability_score': round(pitch_stability, 2),
            'monotone_score': round(monotone_score, 2),  # 0 = not monotone, 1 = very monotone
            'speech_rate_consistency': round(speech_rate_consistency, 2),
            'silence_percentage': round(silence_percentage, 2),
            'voice_confidence': round(min(1, voice_confidence), 2),
            'duration_seconds': round(duration_seconds, 2)
        }
    
    except Exception as e:
        print(f"Error in advanced voice analysis: {str(e)}")
        return {
            'average_pitch': 0,
            'pitch_variation': 0,
            'pitch_range': 0,
            'pitch_stability_score': 0.5,
            'monotone_score': 0.5,
            'speech_rate_consistency': 0.5,
            'silence_percentage': 0,
            'voice_confidence': 0.5,
            'error': str(e)
        }


def get_voice_feedback(voice_analysis: Dict) -> str:
    """
    Generate AI feedback based on voice analysis
    """
    feedback = []
    
    # Monotone feedback
    monotone_score = voice_analysis.get('monotone_score', 0.5)
    if monotone_score > 0.7 and voice_analysis.get('pitch_variation', 0) < 20:
        feedback.append("⚠️ Your voice sounds monotone. Try to vary your pitch and intonation to sound more engaging.")
    elif monotone_score < 0.3:
        feedback.append("✅ Great vocal variety! You use good pitch variation to keep the listener engaged.")
    else:
        feedback.append("✅ Your pitch variation is good - nice vocal dynamics.")
    
    # Pitch stability feedback
    pitch_stability = voice_analysis.get('pitch_stability_score', 0.5)
    if pitch_stability > 0.8:
        feedback.append("✅ Your voice is stable and steady - projects confidence.")
    elif pitch_stability < 0.4:
        if voice_analysis.get('silence_percentage', 0) > 30:
            feedback.append("⚠️ Your voice sounds shaky or uncertain. Try to speak more smoothly without long pauses.")
        else:
            feedback.append("⚠️ Your voice lacks stability. Speak with more confidence and authority.")
    
    # Confidence feedback
    voice_confidence = voice_analysis.get('voice_confidence', 0.5)
    if voice_confidence > 0.8:
        feedback.append("✅ Excellent! Your voice conveys strong confidence and conviction.")
    elif voice_confidence > 0.6:
        feedback.append("💡 Your voice confidence is good. Try to reduce filler words and pauses for even more impact.")
    else:
        feedback.append("💡 Speak with more conviction. Avoid long pauses and speak at a steady rate.")
    
    # Silence feedback
    silence_percentage = voice_analysis.get('silence_percentage', 0)
    speech_rate_consistency = voice_analysis.get('speech_rate_consistency', 0.5)
    
    if silence_percentage > 35:
        feedback.append(f"⚠️ You had {silence_percentage:.1f}% silence/pauses. Try to maintain a steady speaking pace without long pauses.")
    elif silence_percentage > 20:
        feedback.append(f"💡 You had {silence_percentage:.1f}% silence. Reduce pauses to improve flow.")
    else:
        feedback.append("✅ Good pacing with minimal unnecessary pauses.")
    
    # Pitch range feedback
    pitch_range = voice_analysis.get('pitch_range', 0)
    if pitch_range < 50:
        feedback.append("💡 Your pitch range is narrow. Expand your vocal range to sound more dynamic.")
    elif pitch_range > 300:
        feedback.append("✅ Excellent pitch range - you sound natural and engaging.")
    else:
        feedback.append("✅ Your pitch range is good and professional.")
    
    return " | ".join(feedback)
