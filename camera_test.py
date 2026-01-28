import cv2

for i in range(5):
    cam = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    if cam.isOpened():
        print(f"Camera index {i} works")
        cam.release()
        break
    cam.release()
