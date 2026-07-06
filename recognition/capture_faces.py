import cv2
import os
import sys

# ==========================================
# Get Student Details from Django
# ==========================================

if len(sys.argv) < 3:
    print("Usage: python capture_faces.py <student_id> <student_name>")
    sys.exit(1)

student_id = sys.argv[1].strip()
student_name = sys.argv[2].strip()

folder_name = f"{student_id}_{student_name}"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(BASE_DIR, "dataset", folder_name)

os.makedirs(dataset_path, exist_ok=True)

# ==========================================
# Load Face Detector
# ==========================================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_detector.empty():
    print("Error loading Haar Cascade.")
    sys.exit(1)

# ==========================================
# Open Camera
# ==========================================

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not camera.isOpened():
    print("Unable to access camera.")
    sys.exit(1)

print("=" * 50)
print(f"Student : {student_name}")
print("Press 'C' to Start Capture")
print("Press 'Q' to Quit")
print("=" * 50)

capture = False
sample_count = 0
frame_skip = 0

while True:

    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(120, 120)
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        if capture:

            frame_skip += 1

            if frame_skip % 3 == 0:

                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                sample_count += 1

                filename = os.path.join(
                    dataset_path,
                    f"{sample_count}.jpg"
                )

                cv2.imwrite(filename, face)

                cv2.putText(
                    frame,
                    f"Captured : {sample_count}/10",
                    (10, 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

    cv2.putText(
        frame,
        "Press C to Start | Q to Exit",
        (10, 460),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Images : {sample_count}/10",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("Face Registration", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("c") or key == ord("C"):
        capture = True

    if key == ord("q") or key == 27:
        break

    if sample_count >= 10:
        print("10 Images Captured Successfully.")
        break

camera.release()
cv2.destroyAllWindows()

print("Registration Completed Successfully.")