import cv2
import os
import csv
import pickle
from datetime import datetime

# ==========================
# Load Model
# ==========================

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("recognition/trainer/trainer.yml")

with open("recognition/trainer/labels.pkl", "rb") as f:
    labels = pickle.load(f)

# Reverse Dictionary
names = {}
for name, label in labels.items():
    names[label] = name

# ==========================
# Face Detector
# ==========================

faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

font = cv2.FONT_HERSHEY_SIMPLEX

attendance_file = "recognition/attendance/attendance.csv"

os.makedirs("recognition/attendance", exist_ok=True)

if not os.path.exists(attendance_file):
    with open(attendance_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Student", "Time"])

marked = set()

cam = cv2.VideoCapture(0)

while True:

    ret, img = cam.read()

    if not ret:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(80,80)
    )

    for (x,y,w,h) in faces:

        label, confidence = recognizer.predict(gray[y:y+h,x:x+w])

        if confidence < 80:

            person = names.get(label, "Unknown")

            cv2.putText(
                img,
                f"{person} {round(confidence,1)}",
                (x,y-10),
                font,
                0.8,
                (0,255,0),
                2
            )

            if person not in marked:

                with open(attendance_file,"a",newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow([
                        person,
                        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                    ])

                marked.add(person)

        else:

            cv2.putText(
                img,
                "Unknown",
                (x,y-10),
                font,
                0.8,
                (0,0,255),
                2
            )

        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

    cv2.imshow("Face Recognition Attendance",img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()