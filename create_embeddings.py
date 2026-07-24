import os
import cv2
import pickle
import numpy as np
from insightface.app import FaceAnalysis


# Load InsightFace Model
app = FaceAnalysis()
app.prepare(ctx_id=0)


# Faces folder path
faces_folder = "faces"

# Store embeddings
data = []


# Loop through students
for student_name in os.listdir(faces_folder):

    student_path = os.path.join(faces_folder, student_name)

    if not os.path.isdir(student_path):
        continue

    print(f"Processing: {student_name}")


    # Read each image
    for image_name in os.listdir(student_path):

        image_path = os.path.join(
            student_path,
            image_name
        )

        img = cv2.imread(image_path)

        if img is None:
            continue


        # Detect face
        faces = app.get(img)


        if len(faces) > 0:

            face = faces[0]

            embedding = face.embedding


            data.append({
                "name": student_name,
                "embedding": embedding
            })


            print(f"Saved embedding: {image_name}")


# Save database
with open("face_database.pkl", "wb") as f:
    pickle.dump(data, f)


print("Face database created successfully!")