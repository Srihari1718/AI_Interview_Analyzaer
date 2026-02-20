
import cv2
import os
from moviepy import VideoFileClip
import logging

# Suppress verbose output
logging.basicConfig(level=logging.ERROR)

def extract_audio(video_path, output_audio):
    try:
        clip = VideoFileClip(video_path)
        clip.audio.write_audiofile(output_audio, verbose=False, logger=None)
        clip.close()
    except Exception as e:
        raise Exception(f"Failed to extract audio: {str(e)}")

def extract_frames(video_path, output_folder):
    os.makedirs(output_folder, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    frame_id = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imwrite(f"{output_folder}/frame_{frame_id}.jpg", frame)
        frame_id += 1
        
    cap.release()
