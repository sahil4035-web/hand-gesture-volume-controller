# Hand Gesture Volume Controller

## Project Overview

Hand Gesture Volume Controller is a Computer Vision application that allows users to control the system volume using hand gestures captured through a webcam. The project uses OpenCV and MediaPipe for real-time hand tracking and Pycaw for controlling the system audio volume.

By measuring the distance between the thumb and index finger, the application adjusts the computer's volume level without requiring a keyboard or mouse.

---

## Problem Statement

Develop a Hand Gesture Volume Controller using Python, OpenCV, and MediaPipe that enables users to control the system volume through hand gestures detected by a webcam.

The system should track hand landmarks in real time, recognize specific gestures, and map them to volume levels while ensuring smooth and responsive performance.

---

## Features

* Real-time webcam video capture
* Hand landmark detection using MediaPipe
* Volume control using thumb and index finger distance
* Visual volume bar display
* Percentage volume indicator
* Smooth gesture tracking
* Real-time hand landmark visualization
* User-friendly interface
* Exit application using keyboard key

---

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* Pycaw
* Comtypes

---

## Required Libraries

Install the required libraries:

```bash
pip install opencv-python mediapipe numpy pycaw comtypes
```

---

## Project Workflow

1. Capture video from webcam.
2. Detect hand using MediaPipe Hands.
3. Identify thumb tip and index finger tip landmarks.
4. Calculate the distance between the two fingers.
5. Convert distance into volume range.
6. Adjust system volume using Pycaw.
7. Display volume percentage and volume bar.
8. Continuously update volume based on hand movement.
9. Exit application using the 'Q' key.

---

## Hand Gesture Control

| Gesture                          | Action                   |
| -------------------------------- | ------------------------ |
| Thumb and Index Finger Close     | Low Volume               |
| Thumb and Index Finger Far Apart | High Volume              |
| Continuous Finger Movement       | Smooth Volume Adjustment |
| Press Q                          | Exit Application         |

---

## System Requirements

### Hardware

* Webcam
* Windows Computer

### Software

* Python 3.10 or later
* Visual Studio Code / Jupyter Notebook

---

## Project Structure

```text
Hand_Gesture_Volume_Controller/
│
├── volume_controller.py
├── README.md
└── requirements.txt
```

---

## Expected Output

* Hand landmarks displayed on screen.
* Volume bar changes according to finger distance.
* Real-time volume percentage display.
* Smooth volume control without touching the keyboard.
* Responsive gesture recognition.

---

## Learning Outcomes

After completing this project, students will learn:

* OpenCV video processing
* MediaPipe hand tracking
* Real-time computer vision
* Human-Computer Interaction (HCI)
* Gesture recognition systems
* Audio control using Python
* Coordinate mapping techniques
* Practical AI and Computer Vision applications

---

## Applications

* Touchless system control
* Smart home interfaces
* Accessibility solutions
* Interactive presentations
* Gesture-based computing
* Human-Computer Interaction research

---

## Future Enhancements

* Brightness control using gestures
* Media player control (Play/Pause)
* Multi-hand gesture support
* Gesture-based application launcher
* Voice assistant integration
* AI-powered gesture customization

---

## Conclusion

The Hand Gesture Volume Controller demonstrates how Computer Vision can be used to create natural and touchless interaction systems. By combining OpenCV, MediaPipe, and Pycaw, users can control system volume efficiently through simple hand gestures, providing an intuitive and modern user experience.

---

## Author

Sahil Sutar 

Diploma in ComputerEngineering

AI & Machine Learning / Computer Vision Project
