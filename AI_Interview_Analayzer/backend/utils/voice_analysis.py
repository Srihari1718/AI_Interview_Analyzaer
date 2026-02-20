# backend/utils/voice_analysis.py

import librosa
import numpy as np

def analyze_voice(audio_path):
    y, sr = librosa.load(audio_path)
    
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[magnitudes > np.median(magnitudes)]
    
    pitch_variation = np.std(pitch_values)
    
    return round(pitch_variation, 2)
