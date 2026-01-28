import cv2

# Load trained model ONCE
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("data/face_model.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def is_authorized_face():
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # ✅ FORCE DIRECTSHOW
    if not cam.isOpened():
        return False

    ret, frame = cam.read()
    cam.release()

    if not ret or frame is None:
        return False   # ✅ PREVENT MSMF ERROR

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        _, confidence = recognizer.predict(gray[y:y+h, x:x+w])
        if confidence < 60:   # lower = better
            return True

    return False
