import cv2
import numpy as np
import os

recognizer = cv2.face.LBPHFaceRecognizer_create()
faces = []
ids = []

path = "data/faces"

for file in os.listdir(path):
    img = cv2.imread(f"{path}/{file}", cv2.IMREAD_GRAYSCALE)
    faces.append(img)
    ids.append(1)

recognizer.train(faces, np.array(ids))
recognizer.save("data/face_model.yml")

print("Face model trained.")
