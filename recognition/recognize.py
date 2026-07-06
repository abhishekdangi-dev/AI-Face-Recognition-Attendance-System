import os
import cv2
import csv
import pickle
from datetime import datetime

# ==========================================
# Paths
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TRAINER_FILE = os.path.join(BASE_DIR, "trainer", "trainer.yml")
LABEL_FILE = os.path.join(BASE_DIR, "trainer", "labels.pkl")

ATTENDANCE_DIR = os.path.join(BASE_DIR, "attendance")
ATTENDANCE_FILE = os.path.join(ATTENDANCE_DIR, "attendance.csv")

os.makedirs(ATTENDANCE_DIR, exist_ok=True)

# ==========================================
# Check Model Files
# ==========================================

if not os.path.exists(TRAINER_FILE):
    print("Trainer model not found.")
    exit()

if not os.path.exists(LABEL_FILE):
    print("labels.pkl not found.")
    exit()

# ==========================================
# Load Recognizer
# ==========================================

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(TRAINER_FILE)

with open(LABEL_FILE, "rb") as file:
    labels = pickle.load(file)

names = {v: k for k, v in labels.items()}

# ==========================================
# Face Detector
# ==========================================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# ==========================================
# Attendance File
# ==========================================

if not os.path.exists(ATTENDANCE_FILE):

    with open(ATTENDANCE_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Student ID",
            "Student Name",
            "Date",
            "Time"
        ])

# ==========================================
# Already Marked Today
# ==========================================

today = datetime.now().strftime("%d-%m-%Y")

marked = set()

with open(ATTENDANCE_FILE, "r") as file:

    reader = csv.reader(file)

    next(reader, None)

    for row in reader:

        if len(row) >= 4 and row[2] == today:

            marked.add(row[0])

# ==========================================
# Camera
# ==========================================

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("\nFace Recognition Started")
print("Press Q to Exit\n")

while True:

    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(100,100)
    )

    for (x,y,w,h) in faces:

        face = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face)

        if confidence < 65:

            data = names[label]

            if "_" in data:
                student_id, student_name = data.split("_",1)
            else:
                student_id = data
                student_name = data

            confidence_text = f"{100-confidence:.1f}%"

            cv2.rectangle(
                frame,
                (x,y),
                (x+w,y+h),
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                student_name,
                (x,y-30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                confidence_text,
                (x,y-8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255,255,0),
                2
            )

            if student_id not in marked:

                now = datetime.now()

                with open(ATTENDANCE_FILE,"a",newline="") as file:

                    writer = csv.writer(file)

                    writer.writerow([
                        student_id,
                        student_name,
                        now.strftime("%d-%m-%Y"),
                        now.strftime("%H:%M:%S")
                    ])

                marked.add(student_id)

                print(f"{student_name} Attendance Marked")

        else:

            cv2.rectangle(
                frame,
                (x,y),
                (x+w,y+h),
                (0,0,255),
                2
            )

            cv2.putText(
                frame,
                "Unknown",
                (x,y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,0,255),
                2
            )

    cv2.imshow(
        "Face Recognition Attendance System",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q") or key == 27:
        break

camera.release()
cv2.destroyAllWindows()

print("Recognition Stopped.")