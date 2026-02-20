import mediapipe as mp
import cv2

def detect_body_language(video_path):
    cap = cv2.VideoCapture(video_path)
    pose = mp.solutions.pose.Pose()

    excessive_movement = 0
    frames = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frames += 1
        results = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if results.pose_landmarks:
            excessive_movement += 1

    cap.release()
    return round((excessive_movement / frames) * 100, 2)
