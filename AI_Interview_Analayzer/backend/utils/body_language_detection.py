"""
Body Language Detection using MediaPipe Pose
"""
import cv2
import mediapipe as mp
import numpy as np
from typing import Dict, List
import logging

logging.basicConfig(level=logging.ERROR)


def calculate_body_language(video_path: str) -> Dict:
    """
    Detect body language including posture, head movement, and gestures
    
    Returns:
        {
            'head_movement_score': 0.75,  # 0-1, lower is better (less head movement)
            'posture_score': 0.85,  # 0-1, higher is better
            'gesture_frequency': 0.6,  # hands movement frequency
            'slouching_frames': [],  # frames where posture is bad
            'excessive_movement_frames': [],
            'feedback': "..."
        }
    """
    try:
        mp_pose = mp.solutions.pose
        pose = mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True
        )
        
        cap = cv2.VideoCapture(video_path)
        frame_count = 0
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        head_movements = []
        posture_scores = []
        gesture_movements = []
        slouching_frames = []
        excessive_movement_frames = []
        
        prev_head_position = None
        prev_hand_positions = None
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Skip frames for performance
            if frame_count % 5 != 0:
                continue
            
            try:
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = pose.process(rgb_frame)
                
                if results.pose_landmarks:
                    landmarks = results.pose_landmarks.landmark
                    
                    # Get key body points
                    left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value]
                    right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]
                    left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP.value]
                    right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value]
                    nose = landmarks[mp_pose.PoseLandmark.NOSE.value]
                    
                    left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value]
                    right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value]
                    left_elbow = landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value]
                    right_elbow = landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value]
                    
                    # Calculate posture score (spine angle)
                    shoulder_mid_y = (left_shoulder.y + right_shoulder.y) / 2
                    hip_mid_y = (left_hip.y + right_hip.y) / 2
                    
                    # Check if slouching (hip too close to shoulder in Y axis)
                    slouch_distance = abs(hip_mid_y - shoulder_mid_y)
                    
                    if slouch_distance < 0.15:  # Threshold for slouching
                        slouching_frames.append(frame_count)
                        posture_score = 0.5
                    else:
                        # Good posture
                        posture_score = 0.9 if abs(left_shoulder.y - right_shoulder.y) < 0.05 else 0.7
                    
                    posture_scores.append(posture_score)
                    
                    # Calculate head movement
                    current_head_position = (nose.x, nose.y)
                    
                    if prev_head_position is not None:
                        head_movement = np.sqrt(
                            (current_head_position[0] - prev_head_position[0]) ** 2 +
                            (current_head_position[1] - prev_head_position[1]) ** 2
                        )
                        head_movements.append(head_movement)
                        
                        # Flag excessive head movement
                        if head_movement > 0.1:
                            excessive_movement_frames.append(frame_count)
                    
                    prev_head_position = current_head_position
                    
                    # Calculate hand/gesture movement
                    current_hand_positions = (
                        left_wrist.x, left_wrist.y,
                        right_wrist.x, right_wrist.y
                    )
                    
                    if prev_hand_positions is not None:
                        hand_movement = np.sqrt(
                            (current_hand_positions[0] - prev_hand_positions[0]) ** 2 +
                            (current_hand_positions[1] - prev_hand_positions[1]) ** 2 +
                            (current_hand_positions[2] - prev_hand_positions[2]) ** 2 +
                            (current_hand_positions[3] - prev_hand_positions[3]) ** 2
                        )
                        gesture_movements.append(hand_movement)
                    
                    prev_hand_positions = current_hand_positions
            
            except Exception as e:
                continue
        
        cap.release()
        pose.close()
        
        # Calculate aggregates
        avg_head_movement = np.mean(head_movements) if head_movements else 0
        avg_posture_score = np.mean(posture_scores) if posture_scores else 0.5
        avg_gesture_frequency = np.mean(gesture_movements) if gesture_movements else 0
        
        # Normalize scores to 0-1
        head_movement_score = min(1.0, avg_head_movement * 2)  # Higher movement = lower score
        gesture_frequency = min(1.0, avg_gesture_frequency)
        
        # Calculate percentages
        slouching_percentage = (len(slouching_frames) / frame_count * 100) if frame_count > 0 else 0
        excessive_movement_percentage = (len(excessive_movement_frames) / frame_count * 100) if frame_count > 0 else 0
        
        return {
            'head_movement_score': round(1 - min(1.0, head_movement_score), 2),  # Invert: lower movement = higher score
            'posture_score': round(avg_posture_score, 2),
            'gesture_frequency': round(gesture_frequency, 2),
            'slouching_percentage': round(slouching_percentage, 2),
            'excessive_movement_percentage': round(excessive_movement_percentage, 2),
            'slouching_frames': len(slouching_frames),
            'excessive_movement_frames': len(excessive_movement_frames),
            'total_frames_analyzed': frame_count
        }
    
    except Exception as e:
        print(f"Error in body language detection: {str(e)}")
        return {
            'head_movement_score': 0.5,
            'posture_score': 0.5,
            'gesture_frequency': 0.5,
            'slouching_percentage': 0.0,
            'excessive_movement_percentage': 0.0,
            'error': str(e)
        }


def get_body_language_feedback(body_language: Dict) -> str:
    """
    Generate AI feedback based on body language analysis
    """
    feedback = []
    
    # Posture feedback
    if body_language.get('posture_score', 0) > 0.8:
        feedback.append("✅ Excellent posture! You maintained a professional, upright position throughout.")
    elif body_language.get('posture_score', 0) > 0.6:
        feedback.append("⚠️ Your posture was good overall, but try to sit even more upright.")
    else:
        feedback.append("⚠️ You appeared to be slouching. Sit up straight to project confidence.")
    
    # Head movement feedback
    slouching_percentage = body_language.get('slouching_percentage', 0)
    if slouching_percentage > 20:
        feedback.append(f"⚠️ You were slouching {slouching_percentage:.1f}% of the time. Maintain a straight back.")
    
    # Excessive movement feedback
    excessive_movement_percentage = body_language.get('excessive_movement_percentage', 0)
    if excessive_movement_percentage > 30:
        feedback.append(f"💡 You had excessive head movement {excessive_movement_percentage:.1f}% of the time. Try to keep your head steady.")
    elif excessive_movement_percentage > 10:
        feedback.append("💡 Reduce head movement and keep your focus on the camera.")
    else:
        feedback.append("✅ Great! You maintained steady head position and good eye level with the camera.")
    
    # Gesture feedback
    gesture_frequency = body_language.get('gesture_frequency', 0)
    if gesture_frequency < 0.3:
        feedback.append("💡 Tip: Use natural hand gestures to emphasize your points and show confidence.")
    elif gesture_frequency > 0.7:
        feedback.append("💡 Tip: You use many hand gestures - make sure they support your message and aren't distracting.")
    else:
        feedback.append("✅ Your hand gestures are well-balanced and professional.")
    
    return " | ".join(feedback)
