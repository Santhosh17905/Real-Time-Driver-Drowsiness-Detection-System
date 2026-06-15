# 🚗 Driver Drowsiness Detection System

A real-time AI-powered Driver Monitoring System (DMS) that detects driver drowsiness using computer vision, facial landmark detection, and Eye Aspect Ratio (EAR) analysis. The system continuously monitors the driver's eyes through a webcam feed and triggers audio and voice alerts when signs of fatigue or drowsiness are detected.

---

## 📌 Overview

Driver fatigue is one of the leading causes of road accidents worldwide. This project leverages Computer Vision and Machine Learning techniques to monitor a driver's alertness in real-time and provide immediate warnings when drowsiness is detected.

The system uses facial landmark detection to track eye movements and calculates the Eye Aspect Ratio (EAR) to determine whether the driver's eyes remain closed for an extended period.

When drowsiness is detected, the system:

* Plays an alarm sound
* Provides voice warnings
* Captures screenshots
* Logs incidents with timestamps
* Tracks fatigue-related events

---

## ✨ Features

### 👁️ Real-Time Eye Monitoring

* Detects and tracks facial landmarks using dlib
* Monitors both eyes continuously
* Calculates Eye Aspect Ratio (EAR)

### 😴 Drowsiness Detection

* Detects prolonged eye closure
* Identifies fatigue-related behavior
* Adjustable sensitivity thresholds

### 🔊 Alert System

* Audio alarm notifications
* Voice-based warnings using Text-to-Speech
* Immediate visual warnings on screen

### 📸 Incident Capture

* Automatically captures screenshots when drowsiness is detected
* Stores evidence for later analysis

### 📝 Event Logging

* Records all drowsiness events
* Stores timestamps
* Tracks fatigue scores

### ⚙️ Configurable Parameters

* Customizable EAR threshold
* Adjustable frame sensitivity
* Flexible alert behavior

---

## 🏗️ System Architecture

```text
Webcam Feed
      │
      ▼
Face Detection (dlib)
      │
      ▼
Facial Landmark Detection
      │
      ▼
Eye Landmark Extraction
      │
      ▼
EAR Calculation
      │
      ▼
Drowsiness Analysis
      │
      ▼
┌─────────────┬─────────────┬─────────────┐
│ Alarm       │ Screenshot  │ Log Event   │
└─────────────┴─────────────┴─────────────┘
```

---

## 🛠️ Technology Stack

| Technology | Purpose                          |
| ---------- | -------------------------------- |
| Python     | Core Programming Language        |
| OpenCV     | Computer Vision Operations       |
| Dlib       | Face & Facial Landmark Detection |
| imutils    | Image Processing Utilities       |
| NumPy      | Numerical Computation            |
| Pandas     | Log Management                   |
| SciPy      | Distance Calculations            |
| pyttsx3    | Voice Alerts                     |
| pygame     | Audio Alarm Playback             |

---

## 📂 Project Structure

```text
Driver_Drowsiness_Detection
│
├── main2.py                          # Main drowsiness detection script
├── main.py                           # Alternative main script
├── generate_wakeup.py                # Wakeup audio generation
├── README.md                         # Project documentation
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Git ignore file
│
├── src/                              # Source code modules
│   ├── alerts.py                     # Audio & voice alert system
│   ├── detector.py                   # Face detection logic
│   ├── analytics.py                  # Data analytics module
│   ├── logger.py                     # Logging utilities
│   ├── dashboard.py                  # Dashboard (empty - for future)
│   └── __pycache__/                  # Python cache
│
├── assets/                           # Media files
│   ├── Alarm.wav                     # Alarm sound (used)
│   ├── alarm1.wav                    # Alternative alarms
│   ├── alarm2.wav
│   ├── alarm3.wav
│   ├── wakeup.wav                    # Wakeup sound
│   └── driverimage.png               # Driver image (not used)
│
├── models/                           # ML models
│   └── shape_predictor_68_face_landmarks.dat  # Dlib facial landmarks
│
├── logs/                             # Application logs
│   ├── incidents.csv                 # Drowsiness incidents log
│   └── session_logs.txt              # Session details
│
├── screenshots/                      # Captured images
│   └── drowsy_*.jpg                  # Screenshots when drowsy detected
│
└── reports/                          # Reports (empty)
```

---

## ⚙️ Configuration

The system uses the following parameters:

```python
EAR_THRESHOLD = 0.25
EAR_CONSEC_FRAMES = 20
```

### EAR_THRESHOLD

Determines when eyes are considered closed.

```python
EAR_THRESHOLD = 0.25
```

Lower values:

* Less sensitive

Higher values:

* More sensitive

---

### EAR_CONSEC_FRAMES

Number of consecutive frames required before triggering drowsiness detection.

```python
EAR_CONSEC_FRAMES = 20
```

Lower values:

* Faster detection

Higher values:

* Reduced false positives

---

## 📥 Installation

### 1. Clone Repository

```bash
git clone https://github.com/santhosh17905

cd Driver-Drowsiness-Detection-System
```

---

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Download Dlib Landmark Model

Download:

shape_predictor_68_face_landmarks.dat

Place it inside:

```text
models/
```

Final structure:

```text
models/
└── shape_predictor_68_face_landmarks.dat
```

---

## ▶️ Usage

Run the application:

```bash
python main2.py
```

Press:

```text
Q
```

to quit.

---

## 🔍 How It Works

### Step 1 — Face Detection

The webcam captures live video.

Dlib detects the driver's face in each frame.

---

### Step 2 — Facial Landmark Detection

The system extracts 68 facial landmark points.

Key regions:

* Left Eye
* Right Eye

---

### Step 3 — Eye Aspect Ratio Calculation

EAR is calculated using vertical and horizontal eye distances.

Formula:

```text
EAR = (A + B) / (2 × C)
```

Where:

* A = Vertical Eye Distance
* B = Vertical Eye Distance
* C = Horizontal Eye Distance

---

### Step 4 — Drowsiness Decision

If:

```text
EAR < EAR_THRESHOLD
```

for

```text
EAR_CONSEC_FRAMES
```

consecutive frames,

the driver is considered drowsy.

---

### Step 5 — Safety Actions

The system:

* Plays Alarm.wav
* Triggers voice warnings
* Saves screenshot
* Writes incident log

---

## 📊 Logging Output

All incidents are stored inside:

```text
logs/incidents.csv
```

Example:

```csv
Timestamp,Event,FatigueScore
2026-02-13 18:12:41,Drowsiness Detected,4.5
2026-02-13 18:25:12,Drowsiness Detected,5.8
```

---

## 📸 Screenshot Output

When drowsiness is detected:

```text
screenshots/
├── drowsy_20260213_181241.jpg
├── drowsy_20260213_182512.jpg
```

Screenshots provide visual evidence of fatigue events.

---

## 🚨 Alert System

### Audio Alarm

```text
assets/Alarm.wav
```

Triggers immediately after drowsiness detection.

---

### Voice Warning

Example:

```text
"Warning. Driver drowsiness detected.
Please take a break."
```

Generated using:

```python
pyttsx3
```

---

## 📈 Future Improvements

* Yawn Detection
* Head Pose Estimation
* Driver Attention Tracking
* Mobile Notifications
* Cloud Logging
* Fleet Monitoring Dashboard
* Deep Learning-Based Drowsiness Detection
* TensorFlow/PyTorch Integration

---

## 🐞 Troubleshooting

### Error: Unable to open shape_predictor_68_face_landmarks.dat

Ensure:

```text
models/
└── shape_predictor_68_face_landmarks.dat
```

exists.

---

### Error: No module named dlib

Install:

```bash
pip install dlib
```

Verify:

```bash
python -c "import dlib"
```

---

### Error: cv2.imshow() Not Working

Remove headless version:

```bash
pip uninstall opencv-python-headless
```

Install:

```bash
pip install opencv-python
```

---

### Camera Not Opening

Check:

* Webcam permissions
* Webcam not used by another application
* Correct camera index

Example:

```python
cv2.VideoCapture(0)
```

Try:

```python
cv2.VideoCapture(1)
```

if needed.

---

## 🎯 Applications

* Smart Vehicles
* Driver Monitoring Systems (DMS)
* Fleet Management
* Public Transportation
* Logistics & Trucking
* Road Safety Research
* Automotive AI Systems

---

## 🤝 Contributing

Contributions, improvements, and feature suggestions are welcome.

Feel free to fork the repository and submit pull requests.

---

## 📜 License

This project is intended for educational, research, and portfolio purposes.

---

## 👨‍💻 Author

Developed as part of an AI & Computer Vision Project Portfolio.

If you found this project useful, consider giving it a ⭐ on GitHub.
