import pygame
import pyttsx3
import threading
from datetime import datetime

# Initialize Audio
pygame.mixer.init()

# Initialize Voice Engine
engine = pyttsx3.init()

ALARM_FILE = "assets/alarm2.wav"

def play_alarm():

    try:
        if not pygame.mixer.music.get_busy():

            pygame.mixer.music.load(
                ALARM_FILE
            )

            pygame.mixer.music.play()

    except Exception as e:

        print(
            f"[ALARM ERROR]: {e}"
        )


def stop_alarm():

    try:

        pygame.mixer.music.stop()

    except:

        pass


def speak_warning():

    try:

        engine.say(
            "Warning. Driver drowsiness detected. Please take a break."
        )

        engine.runAndWait()

    except Exception as e:

        print(
            f"[VOICE ERROR]: {e}"
        )


def voice_alert_async():

    threading.Thread(
        target=speak_warning,
        daemon=True
    ).start()


def trigger_emergency_alert():

    print(
        f"[{datetime.now()}] Drowsiness Alert Triggered"
    )

    play_alarm()

    voice_alert_async()