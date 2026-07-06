import os
import cv2
import numpy as np
from PIL import Image
import pickle

dataset_path = "recognition/dataset"
trainer_path = "recognition/trainer"

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
ids = []

label_ids = {}
current_id = 0

for person in os.listdir(dataset_path):

    person_path = os.path.join(dataset_path, person)

    if not os.path.isdir(person_path):
        continue

    if person not in label_ids:
        label_ids[person] = current_id
        current_id += 1

    label = label_ids[person]

    for image_name in os.listdir(person_path):

        image_path = os.path.join(person_path, image_name)

        img = Image.open(image_path).convert("L")
        img_numpy = np.array(img, "uint8")

        faces.append(img_numpy)
        ids.append(label)

if len(faces) == 0:
    print("No training images found!")
    exit()

recognizer.train(faces, np.array(ids))

os.makedirs(trainer_path, exist_ok=True)
recognizer.save(os.path.join(trainer_path, "trainer.yml"))

with open(os.path.join(trainer_path, "labels.pkl"), "wb") as f:
    pickle.dump(label_ids, f)

print("Model Trained Successfully!")
print(label_ids)