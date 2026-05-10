# sender.py
# Hand Gesture Based File Sender

import cv2
import mediapipe as mp
import socket
import math

# ---------------- CONFIG ----------------
FILE_PATH = "sample.txt"      # File to send
RECEIVER_IP = "20.0.0.228"    # Receiver Laptop IP
PORT = 5001
# ----------------------------------------

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Open Camera
cap = cv2.VideoCapture(0)

def send_file():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((RECEIVER_IP, PORT))
        with open(FILE_PATH, "rb") as f:
            s.sendall(f.read())
        s.close()
        print("✅ File Sent Successfully")
    except Exception as e:
        print("❌ Error:", e)

picked = False   # To avoid multiple sends

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            thumb = hand.landmark[4]   # Thumb tip
            index = hand.landmark[8]   # Index finger tip

            distance = math.sqrt(
                (thumb.x - index.x) ** 2 +
                (thumb.y - index.y) ** 2
            )

            # Pinch Gesture Detection
            if distance < 0.04 and not picked:
                picked = True
                send_file()

            if distance > 0.06:
                picked = False

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    cv2.putText(
        frame,
        "Pinch (Thumb + Index) to Send File",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("Sender", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
