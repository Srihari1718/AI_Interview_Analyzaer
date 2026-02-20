# backend/utils/eye_contact.py

import cv2
import mediapipe as mp
import numpy as np

def calculate_eye_contact(video_path):
    cap = cv2.VideoCapture(video_path)
    face_mesh = mp.solutions.face_mesh.FaceMesh()
    
    total_frames = 0
    eye_contact_frames = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)
        
        total_frames += 1
        
        if results.multi_face_landmarks:
            eye_contact_frames += 1
    
    cap.release()
    
    percentage = (eye_contact_frames / total_frames) * 100
    return round(percentage, 2)
