import cv2
import os

# -------------------------
# Student Details
# -------------------------
student_id = input("Enter Student ID: ").strip()
student_name = input("Enter Student Name: ").strip()

save_path = os.path.join(
    os.path.dirname(__file__),
    "dataset",
    f"{student_id}_{student_name}"
)

os.makedirs(save_path, exist_ok=True)

print("Images will be saved to:", save_path)

# -------------------------
# Load Face Detector
# -------------------------
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Face detector not loaded!")
    exit()

# -------------------------
# Camera
# -------------------------
cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Camera not found!")
    exit()

print("\n==============================")
print("Press 'C' to Start Capture")
print("Press 'Q' or 'ESC' to Quit")
print("==============================\n")

capture = False
count = 0
frame_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera Error!")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(100, 100)
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        if capture:

            frame_count += 1

            # Save every 2nd frame
            if frame_count % 2 == 0:

                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                count += 1

                filename = os.path.join(save_path, f"{count}.jpg")

                cv2.imwrite(filename, face)

                print(f"Saved Image {count}")

    cv2.putText(
        frame,
        f"Images : {count}/10",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1) & 0xFF

    # Close if window is closed
    if cv2.getWindowProperty("Capture Faces", cv2.WND_PROP_VISIBLE) < 1:
        break

    # Start Capture
    if key == ord('c') or key == ord('C'):
        capture = True
        print("Capture Started...")

    # Quit
    if key == ord('q') or key == ord('Q') or key == 27:
        print("Closing Camera...")
        break

    # Stop after 10 Images
    if count >= 10:
        print("\n10 Images Captured Successfully!")
        break

cap.release()
cv2.destroyAllWindows()

print("Done.")