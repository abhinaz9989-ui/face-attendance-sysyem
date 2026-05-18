import cv2
import pandas as pd
from datetime import datetime

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Start webcam
cap = cv2.VideoCapture(0)

name = input("Enter Student Name: ")

attendance_marked = False
def markAttendance(name):
    now = datetime.now()

    date = now.strftime('%Y-%m-%d')
    time = now.strftime('%H:%M:%S')

    data = {
        "Name": [name],
        "Date": [date],
        "Time": [time]
    }

    df = pd.DataFrame(data)

    df.to_csv(
        'Attendance.csv',
        mode='a',
        header=False,
        index=False
    )

while True:
    success, img = cap.read()

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        1.3,
        5
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            img,
            (x, y),
            (x+w, y+h),
            (255, 0, 0),
            2
        )

        cv2.putText(
            img,
            name,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

        if not attendance_marked:
            markAttendance(name)
            attendance_marked = True

    cv2.imshow('Face Attendance System', img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()