import cv2
import winsound
import pyttsx3
import time

engine = pyttsx3.init()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("data/face_model.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def start_intruder_detection():
    cam = cv2.VideoCapture(1, cv2.CAP_DSHOW)  # ✅ DIRECTSHOW
    time.sleep(2)  # allow camera to initialize

    if not cam.isOpened():
        return

    while True:
        ret, frame = cam.read()
        if not ret or frame is None:
            continue   # ✅ DO NOT CRASH

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            _, confidence = recognizer.predict(gray[y:y+h, x:x+w])
            if confidence > 70:
                winsound.Beep(2500, 800)
                engine.say("Warning! Unauthorized person detected")
                engine.runAndWait()
