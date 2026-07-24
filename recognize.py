import cv2
import pickle
import numpy as np
import time
from insightface.app import FaceAnalysis
from numpy.linalg import norm
from attendance import mark_attendance
from datetime import datetime

# Load Face Database
with open("face_database.pkl", "rb") as f:
    database = pickle.load(f)

print("Database Loaded Successfully!")


# Load InsightFace Model
app = FaceAnalysis()
app.prepare(ctx_id=0, det_size=(320, 320))


# Open Camera
cap = cv2.VideoCapture(0)

print("Camera Started")


# Store attendance
marked_names = set()
attendance_time = ""
attendance_message = ""

close_camera = False
close_time = 0


while True:

    ret, frame = cap.read()

    if not ret:
        break


    faces = app.get(frame)


    for face in faces:

        embedding = face.embedding

        best_match = "Unknown"
        highest_score = 0


        # Compare face embedding
        for person in database:

            saved_embedding = person["embedding"]

            score = np.dot(
                embedding,
                saved_embedding
            ) / (
                norm(embedding) * norm(saved_embedding)
            )


            if score > highest_score:
                highest_score = score
                best_match = person["name"]



        # Face coordinates
        x1, y1, x2, y2 = map(int, face.bbox)



        if highest_score > 0.4:

            # Green box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0,255,0),
                2
            )


            # Show name
            cv2.putText(
                frame,
                best_match,
                (x1, y2+30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )


            # Mark attendance once
            if best_match not in marked_names:

                mark_attendance(best_match)

                marked_names.add(best_match)

                attendance_message = "Attendance Marked!"
                attendance_time = datetime.now().strftime("%H:%M:%S")

                close_camera = True

                close_time = time.time()

                print(
                    f"Attendance marked for {best_match}"
                )


        else:

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0,0,255),
                2
            )


            cv2.putText(
                frame,
                "Unknown",
                (x1, y2+30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )



    # Show attendance message
    if attendance_message:
         cv2.putText(
        frame,
        attendance_message,
        (50,50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )
         cv2.putText(
            frame,
            "Time: " + attendance_time,
            (50,90),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )



    cv2.imshow(
        "Smart Attendance System",
        frame
        
    )
    cv2.waitKey(1)

    # Close camera after 3 seconds
    if close_camera:

        if time.time() - close_time > 3:
            break



    # Manual exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break



cap.release()
cv2.destroyAllWindows()