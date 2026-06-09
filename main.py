import cv2
import os
import time
from datetime import datetime


# =========================
# CREATE FOLDERS
# =========================

os.makedirs("screenshots", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# =========================
# LOG FILE
# =========================

LOG_FILE = "logs/cheating_log.txt"


def write_log(message):

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as log:
        log.write(f"[{now}] {message}\n")


# =========================
# SAVE SCREENSHOT
# =========================

def save_screenshot(frame, prefix):

    filename = datetime.now().strftime("%Y%m%d_%H%M%S")

    cv2.imwrite(
        f"screenshots/{prefix}_{filename}.jpg",
        frame
    )


# =========================
# LOAD FACE DETECTOR
# =========================

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# =========================
# OPEN WEBCAM
# =========================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

print("Webcam started...")
print("Press Q to quit")

# =========================
# VARIABLES
# =========================

face_missing_start = None

multiple_face_logged = False
missing_face_logged = False

# =========================
# MAIN LOOP
# =========================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to read frame")
        break

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(50, 50)
    )
  

    # =========================
    # MULTIPLE FACE DETECTION
    # =========================

    if len(faces) > 1:

        cv2.putText(
            frame,
            "CHEATING: MULTIPLE FACES",
            (10, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        if not multiple_face_logged:

            write_log(
                "More than one face detected"
            )

            save_screenshot(
                frame,
                "multiple_faces"
            )

            multiple_face_logged = True

    else:
        multiple_face_logged = False

    # =========================
    # FACE MISSING DETECTION
    # =========================

    if len(faces) == 0:

        if face_missing_start is None:
            face_missing_start = time.time()

        elif time.time() - face_missing_start > 3:

            cv2.putText(
                frame,
                "FACE MISSING > 3 SEC",
                (10, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            if not missing_face_logged:

                write_log(
                    "Face not visible for more than 3 seconds"
                )

                save_screenshot(
                    frame,
                    "face_missing"
                )

                missing_face_logged = True

    else:

        face_missing_start = None
        missing_face_logged = False

    # =========================
    # DRAW FACE BOXES
    # =========================

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    # =========================
    # SHOW FACE COUNT
    # =========================

    cv2.putText(
        frame,
        f"Faces Detected: {len(faces)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )
    

    # =========================
    # DISPLAY WINDOW
    # =========================

    cv2.imshow(
        "Online Exam Fraud Detection",
        frame
    )

    # Press Q to quit

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# =========================
# CLEANUP
# =========================

cap.release()
cv2.destroyAllWindows()

print("Program closed.")