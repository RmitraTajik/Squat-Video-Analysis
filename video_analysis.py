import cv2
import mediapipe as mp
import numpy as np
import matplotlib.pyplot as plt
import csv
mp_drawing = mp.solutions.drawing_utils
print(cv2.__version__)
video = cv2.VideoCapture("squat.mov")
output_file = "squat_skeleton.mp4"
fps = video.get(cv2.CAP_PROP_FPS)
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_file, fourcc, fps, (height, width))
print(video.isOpened())
print(video.get(cv2.CAP_PROP_FRAME_COUNT))
print(video.get(cv2.CAP_PROP_FPS))
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False, model_complexity=1)
knee_angles = []
frame_times = []
while True:
    success, frame = video.read()
    if not success:
            break
    if video.get(cv2.CAP_PROP_POS_FRAMES) == 1:
        cv2.imwrite("first_frame.jpg", frame)
    
    frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
    print("frame processed", video.get(cv2.CAP_PROP_POS_FRAMES))
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb_frame)
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
        
        print("body detected")
        print(results.pose_landmarks.landmark[25].x)
        print(results.pose_landmarks.landmark[25].y)
        print(results.pose_landmarks.landmark[23].x)
        print(results.pose_landmarks.landmark[23].y)
        print(results.pose_landmarks.landmark[27].x)
        print(results.pose_landmarks.landmark[27].y)
        knee = np.array([results.pose_landmarks.landmark[25].x, results.pose_landmarks.landmark[25].y])
        hip = np.array([results.pose_landmarks.landmark[23].x, results.pose_landmarks.landmark[23].y])
        ankle = np.array([results.pose_landmarks.landmark[27].x, results.pose_landmarks.landmark[27].y])
        vector1 = hip - knee
        vector2 = ankle - knee
        cos_angle = np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2))
        knee_angle = np.degrees(np.arccos(np.clip(cos_angle, -1.0, 1.0)))
        cv2.putText(frame, f"knee: {knee_angle:.1f} deg", (200 ,100),cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        out.write(frame)
        print("knee angle:", knee_angle)
        knee_angles.append(knee_angle)
        frame_times.append(video.get(cv2.CAP_PROP_POS_MSEC) / 1000)
print("Total knee angles:", len(knee_angles))

out.release()
with open("knee_angles.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Time (s)", "Left Knee Angle (deg)"])
    for time, angle in zip(frame_times, knee_angles):
        writer.writerow([time, angle])

plt.plot(frame_times, knee_angles)
plt.xlabel("Time(s)")
plt.ylabel("knee angle (degrees-)")
plt.title("Left Knee Angle During Squat")
plt.savefig("knee_angle_plot.png", dpi=300, bbox_inches="tight")
plt.show()

