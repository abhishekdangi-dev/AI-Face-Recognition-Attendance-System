import os
import cv2
import pickle
import numpy as np
from PIL import Image

# =====================================
# Paths
# =====================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
TRAINER_DIR = os.path.join(BASE_DIR, "trainer")

os.makedirs(TRAINER_DIR, exist_ok=True)

# =====================================
# Face Recognizer
# =====================================

recognizer = cv2.face.LBPHFaceRecognizer_create(
    radius=1,
    neighbors=8,
    grid_x=8,
    grid_y=8
)

faces = []
labels = []

label_ids = {}
current_id = 0

# =====================================
# Read Dataset
# =====================================

for person in sorted(os.listdir(DATASET_DIR)):

    person_path = os.path.join(DATASET_DIR, person)

    if not os.path.isdir(person_path):
        continue

    label_ids[person] = current_id

    for image in os.listdir(person_path):

        image_path = os.path.join(person_path, image)

        try:

            pil_image = Image.open(image_path).convert("L")

            image_np = np.array(pil_image, dtype="uint8")

            faces.append(image_np)

            labels.append(current_id)

        except Exception as e:

            print(f"Skipped : {image_path}")

    current_id += 1

# =====================================
# Check Images
# =====================================

if len(faces) == 0:

    print("\nNo training images found.")
    exit()

# =====================================
# Train Model
# =====================================

print("\nTraining Started...")

recognizer.train(faces, np.array(labels))

trainer_file = os.path.join(TRAINER_DIR, "trainer.yml")

recognizer.save(trainer_file)

label_file = os.path.join(TRAINER_DIR, "labels.pkl")

with open(label_file, "wb") as file:
    pickle.dump(label_ids, file)

# =====================================
# Done
# =====================================

print("\n===================================")
print("Model Trained Successfully")
print("===================================")
print(f"Students Trained : {len(label_ids)}")
print(f"Images Used      : {len(faces)}")
print("Trainer Saved Successfully")
print("===================================")