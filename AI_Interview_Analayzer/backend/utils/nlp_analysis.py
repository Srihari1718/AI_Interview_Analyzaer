
import whisper
import re
from textblob import TextBlob
import logging

# Suppress verbose output
logging.getLogger("whisper").setLevel(logging.ERROR)

model = whisper.load_model("base", device="cpu")

def analyze_text(audio_path):
    result = model.transcribe(audio_path)
    text = result['text']
    
    words = text.split()
    duration_minutes = result['segments'][-1]['end'] / 60
    
    wpm = len(words) / duration_minutes
    
    fillers = len(re.findall(r"\b(um|uh|like|basically)\b", text.lower()))
    
    sentiment = TextBlob(text).sentiment.polarity
    
    return text, round(wpm,2), fillers, sentiment
