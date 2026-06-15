import cv2
import dlib
import imutils
import winsound
import numpy as np
import pandas as pd
import time
import os

from scipy.spatial import distance as dist
from imutils import face_utils
from datetime import datetime
from src.alerts import trigger_emergency_alert

# ==========================================
# CONFIG
# ==========================================

EAR_THRESHOLD = 0.25
EAR_CONSEC_FRAMES = 20

ALARM_FREQ = 2500
ALARM_DURATION = 1000

MODEL_PATH = "models/shape_predictor_68_face_landmarks.dat"

# ==========================================
# CREATE FOLDERS
# ==========================================

os.makedirs("screenshots", exist_ok=True)
os.makedirs("logs", exist_ok=True)

LOG_FILE = "logs/incidents.csv"

if not os.path.exists(LOG_FILE):
    df = pd.DataFrame(
        columns=[
            "Timestamp",
            "Event",
            "FatigueScore"
        ]
    )
    df.to_csv(LOG_FILE, index=False)

# ==========================================
# EAR
# ==========================================

def eye_aspect_ratio(eye):

    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])

    C = dist.euclidean(eye[0], eye[3])

    ear = (A + B) / (2.0 * C)

    return ear

# ==========================================
# LOGGING
# ==========================================

def log_event(event, score):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    df = pd.DataFrame(
        [[timestamp, event, score]],
        columns=[
            "Timestamp",
            "Event",
            "FatigueScore"
        ]
    )

    df.to_csv(
        LOG_FILE,
        mode="a",
        header=False,
        index=False
    )

# ==========================================
# SCREENSHOT
# ==========================================

def save_screenshot(frame):

    ts = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"screenshots/drowsy_{ts}.jpg"
    )

    cv2.imwrite(filename, frame)

# ==========================================
# INIT
# ==========================================

print("[INFO] Loading Model...")

detector = dlib.get_frontal_face_detector()

predictor = dlib.shape_predictor(
    MODEL_PATH
)

(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS[
    "left_eye"
]

(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS[
    "right_eye"
]

cam = cv2.VideoCapture(0)

counter = 0
blink_count = 0
drowsy_events = 0

drowsy_detected = False

prev_time = time.time()

# ==========================================
# LOOP
# ==========================================

while True:

    ear = 0.0  # Initialize to avoid NameError if no face is detected

    ret, frame = cam.read()

    if not ret:
        break

    frame = imutils.resize(
        frame,
        width=900
    )

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    rects = detector(gray, 0)

    fatigue_score = (
        blink_count * 0.1 +
        drowsy_events * 2
    )

    for rect in rects:

        shape = predictor(
            gray,
            rect
        )

        shape = face_utils.shape_to_np(
            shape
        )

        leftEye = shape[
            lStart:lEnd
        ]

        rightEye = shape[
            rStart:rEnd
        ]

        leftEAR = eye_aspect_ratio(
            leftEye
        )

        rightEAR = eye_aspect_ratio(
            rightEye
        )

        ear = (
            leftEAR +
            rightEAR
        ) / 2.0

        leftHull = cv2.convexHull(
            leftEye
        )

        rightHull = cv2.convexHull(
            rightEye
        )

        cv2.drawContours(
            frame,
            [leftHull],
            -1,
            (0,255,0),
            1
        )

        cv2.drawContours(
            frame,
            [rightHull],
            -1,
            (0,255,0),
            1
        )

        if ear < EAR_THRESHOLD:
            counter += 1
        else:
            if counter >= 3:
                blink_count += 1
            counter = 0
            drowsy_detected = False

        if counter >= EAR_CONSEC_FRAMES:
            if not drowsy_detected:
                drowsy_events += 1
                save_screenshot(frame)
                log_event(
                    "Drowsiness Detected",
                    fatigue_score
                )
                trigger_emergency_alert()
                drowsy_detected = True

            cv2.putText(
                frame,
                "DROWSINESS ALERT!",
                (20,60),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                3
            )

    # =====================================
    # STATUS
    # =====================================

    if counter >= EAR_CONSEC_FRAMES:
        status = "DROWSY"
        color = (0,0,255)
    elif ear < EAR_THRESHOLD:
        status = "SLEEPY"
        color = (0,255,255)
    else:
        status = "ATTENTIVE"
        color = (0,255,0)

    current_time = time.time()

    fps = int(
        1 /
        (
            current_time -
            prev_time
        )
    )

    prev_time = current_time

    cv2.putText(
        frame,
        f"Status: {status}",
        (20,120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    cv2.putText(
        frame,
        f"Blinks: {blink_count}",
        (20,160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Drowsy Events: {drowsy_events}",
        (20,200),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Fatigue Score: {fatigue_score:.2f}",
        (20,240),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"FPS: {fps}",
        (20,280),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"EAR: {ear:.2f}",
        (20,320),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.imshow(
        "Driver Safety Monitoring System",
        frame
    )

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()