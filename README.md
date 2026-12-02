# Squat Video Analysis Using MediaPipe and OpenCV

## Project Overview
This project uses python, openCV, and MediaPipe to analyze squat movements from video. It detects body landmarks, estimates the 2D left knee angle,and visualizes how the angle changes over time.

## Features

##Technologies

Python
OpenCV
MediaPipe
NumPy
Matplotlib

##Outputs

squat_skeleton.mp4
knee_angle_plot.png
knee_angles.csv

Markdown

##Limitations

Knee angles are estimated in 2D and are not clinically validated.
Detects body landmarks using MediaPipe pose.
Calculates the 2D left knee angle.
Displays the skeleton and knee angle on the video.
Plots knee angle changes over time.
Exports knee angle data to a CSV file.