import pyttsx3

engine = pyttsx3.init()

engine.save_to_file(
    "Warning Driver. Please wake up and take a break.",
    "assets/sounds/wakeup.wav"
)

engine.runAndWait()

print("Wakeup audio created")