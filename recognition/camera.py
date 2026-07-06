import cv2

# ==========================================
# Load Face Detector
# ==========================================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_detector.empty():
    print("❌ Error: Haar Cascade file not loaded.")
    exit()

# ==========================================
# Open Camera
# ==========================================

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
camera.set(cv2.CAP_PROP_FPS, 30)

if not camera.isOpened():
    print("❌ Unable to open camera.")
    exit()

print("=" * 50)
print(" Face Detection Camera Started")
print(" Press 'Q' to Exit")
print("=" * 50)

# ==========================================
# Start Camera
# ==========================================

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera Frame Error.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(100, 100)
    )

    # Face Counter
    cv2.putText(
        frame,
        f"Faces Detected : {len(faces)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Face",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Face Detection Camera",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q") or key == 27:
        break

# ==========================================
# Release Camera
# ==========================================

camera.release()
cv2.destroyAllWindows()

print("Camera Closed Successfully.")