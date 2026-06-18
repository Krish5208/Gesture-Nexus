# Gesture Nexus AI

## Real-Time Multi-Hand Gesture Connection System

Gesture Nexus AI is a computer vision project that uses MediaPipe and OpenCV to detect hand landmarks in real time and create dynamic finger-to-finger connections between two hands. The system tracks multiple fingers simultaneously and visualizes interactive gesture networks through live webcam input.

---

## Features

* Real-time hand tracking using MediaPipe
* Two-hand detection support
* Multi-finger gesture recognition
* Dynamic finger-to-finger connection system
* Smooth line rendering with landmark stabilization
* Finger angle-based open/close detection
* Real-time FPS monitoring
* Lightweight and optimized for standard webcams
* Touchless human-computer interaction experiment

---

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* Computer Vision
* Hand Landmark Detection

---

## Project Workflow

1. Capture webcam frames using OpenCV.
2. Detect hand landmarks using MediaPipe Hands.
3. Extract finger landmark coordinates.
4. Determine whether fingers are open or closed using joint angle calculations.
5. Generate dynamic connections between fingers.
6. Apply smoothing to reduce jitter and improve visual stability.
7. Display real-time visualization with FPS monitoring.

---

## Hand Landmarks Used

| Finger | Tip Landmark |
| ------ | ------------ |
| Thumb  | 4            |
| Index  | 8            |
| Middle | 12           |
| Ring   | 16           |
| Pinky  | 20           |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Gesture-Nexus-AI.git
cd Gesture-Nexus-AI
```

Install required libraries:

```bash
pip install opencv-python mediapipe numpy
```

Run the project:

```bash
python laser_beam.py
```

---

## Project Structure

```text
Gesture-Nexus-AI/
│
├── laser_beam.py
├── README.md
├── requirements.txt
└── assets/
```

---

## Applications

* Gesture-Based Interfaces
* Human Computer Interaction (HCI)
* Interactive Installations
* AI-Based Visual Effects
* Computer Vision Learning
* Augmented Reality Experiments
* Touchless Interaction Systems

---

## Future Enhancements

* Energy Beam Effects
* Lightning Connections
* Particle Systems
* Gesture-Based Controls
* Hand Twisting Effects
* Multiplayer Hand Interaction
* Video Recording Support
* Gesture Classification Models
* AR Integration

---

## Performance Optimizations

* Landmark smoothing
* Finger state memory
* Reduced camera resolution for faster processing
* Efficient OpenCV rendering
* Real-time tracking confidence tuning

---

## Author
---
Krish Zalavadiya     
---
B.Tech Information Technology   
---
LDRP Institute of Technology and Research 
---
GitHub: Krish5208
---



