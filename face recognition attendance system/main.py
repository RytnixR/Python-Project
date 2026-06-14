import face_recognition
import cv2
import numpy as np
import csv
from datetime import datetime

# Initialize webcam
video_capture = cv2.VideoCapture(0)

# Load known Faces
Rytnix_image = face_recognition.load_image_file("faces/Rytnix.jpg")
Rytnix_encoding = face_recognition.face_encodings(Rytnix_image)[0]

Sushil_image = face_recognition.load_image_file("faces/Sushil.jpeg")
Sushil_encoding = face_recognition.face_encodings(Sushil_image)[0]

known_face_encodings = [Rytnix_encoding, Sushil_encoding]
known_face_names = ["Rytnix", "Sushil"]

# List of expected students
students = known_face_names.copy()

# Get the current date for the filename
now = datetime.now()
current_date = now.strftime("%d-%m-%Y")

# Open the CSV file to write attendance
f = open(f"{current_date}.csv", "w+", newline="")
lnwriter = csv.writer(f)

while True:
    # Grab a single frame of video
    _, frame = video_capture.read()
    
    # Resize frame to 1/4 size for faster face recognition processing
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    
    # Convert the image from BGR color (which OpenCV uses) to RGB color (which face_recognition uses)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
    
    # Recognize faces in the current frame
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
    
    for face_encoding in face_encodings:
        # See if the face is a match for the known face(s)
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        face_distance = face_recognition.face_distance(known_face_encodings, face_encoding)
        
        # Get the best match
        best_match_index = np.argmin(face_distance)
        
        if matches[best_match_index]:
            name = known_face_names[best_match_index]
            
            # Add text to the video frame so you know it worked
            cv2.putText(frame, name + " Present", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
            
            # If the student is in the expected list, mark them present and remove them
            if name in students:
                students.remove(name)
                print(f"{name} has been marked present.")
                current_time = datetime.now().strftime("%H:%M:%S")
                lnwriter.writerow([name, current_time])
            
    # Display the resulting image
    cv2.imshow("Attendance System", frame)
    
    # Hit 'q' on the keyboard to quit!
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release handle to the webcam and close the file
video_capture.release()
cv2.destroyAllWindows()
f.close()
        

