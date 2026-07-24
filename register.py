import cv2
import os
from insightface.app import FaceAnalysis

# Student Name
student_name = input("Enter Student Name: ").strip().title()

print(f"Registering: {student_name}")

# Create folder for student
student_folder = os.path.join("faces", student_name)

if not os.path.exists(student_folder):
    os.makedirs(student_folder)

print(f"Folder created: {student_folder}")

# Load InsightFace Model
app = FaceAnalysis()
app.prepare(ctx_id=0)


# Open Webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera")
    exit()

image_count = 0
max_images = 5

while True:
    # Read frame
    ret, frame = cap.read()

    if not ret:
        print("Failed to capture frame")
        break

    # Detect faces
    
    faces = app.get(frame)

    for face in faces:
        x1, y1, x2, y2 = map(int, face.bbox)

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

    # Show camera
    cv2.imshow("Face Registration", frame)

    # Keyboard input
    key = cv2.waitKey(1) & 0xFF
    print(key)

    # to save image
    if len(faces) > 0:

     face = faces[0]

    x1, y1, x2, y2 = map(int, face.bbox)

    face_crop = frame[y1:y2, x1:x2]

    image_count += 1

    image_path = os.path.join(
        student_folder,
        f"img_{image_count}.jpg"
    )

    cv2.imwrite(image_path, face_crop)

    print(f"Saved: {image_count}/{max_images}")

    if image_count >= max_images:
        print("Registration Complete!")
        break
    # Press Q to quit
    if key == ord('q'):
        break

# Release camera
cap.release()
cv2.destroyAllWindows()