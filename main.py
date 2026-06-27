import cv2
import time
import os

# -----------------------------
# Check if XML file exists
# -----------------------------
xml_file = "haarcascade_frontalface_default.xml"

if not os.path.exists(xml_file):
    print("ERROR: Haar Cascade XML file not found!")
    print("Make sure 'haarcascade_frontalface_default.xml' is in the same folder.")
    exit()

# -----------------------------
# Load Haar Cascade
# -----------------------------
face_cascade = cv2.CascadeClassifier(xml_file)

if face_cascade.empty():
    print("ERROR: Failed to load Haar Cascade XML file.")
    exit()

# -----------------------------
# Start Webcam
# -----------------------------
cap = cv2.VideoCapture(0)

# If webcam doesn't open, try another camera index
if not cap.isOpened():
    print("Trying another camera...")
    cap = cv2.VideoCapture(1)

# Final webcam check
if not cap.isOpened():
    print("ERROR: Could not open webcam.")
    exit()

# Optional: Reduce resolution for smoother performance
cap.set(3, 640)
cap.set(4, 480)

# Crowd threshold
CROWD_THRESHOLD = 5

# FPS calculation
prev_time = 0

print("Press 'Q' to quit.")

# -----------------------------
# Main Loop
# -----------------------------
while True:

    # Read frame
    ret, frame = cap.read()

    if not ret:
        print("ERROR: Failed to read frame.")
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Count faces
    face_count = len(faces)

    # Draw rectangles around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    # Display people count
    cv2.putText(
        frame,
        f'People Count: {face_count}',
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Crowd alert + snapshot
    if face_count >= CROWD_THRESHOLD:

        cv2.putText(
            frame,
            'ALERT: Crowd Detected!',
            (10, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 0, 255),
            3
        )

        # Save snapshot
        filename = f'crowd_{int(time.time())}.jpg'
        cv2.imwrite(filename, frame)

    # FPS Calculation
    curr_time = time.time()

    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0

    prev_time = curr_time

    cv2.putText(
        frame,
        f'FPS: {int(fps)}',
        (10, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 0),
        2
    )

    # Show output window
    cv2.imshow("AI Crowd Monitoring System", frame)

    # Exit when Q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -----------------------------
# Release Resources
# -----------------------------
cap.release()
cv2.destroyAllWindows()
print("Program closed successfully.")
