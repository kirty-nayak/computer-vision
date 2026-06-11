import cv2
import numpy as np

# Open default webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break

    # Remove mirror effect (horizontal flip)
    frame = cv2.flip(frame, 1)

    # Original dimensions
    h, w = frame.shape[:2]

    # Downscale to quarter size (half width and half height)
    small = cv2.resize(frame, (w // 2, h // 2))

    # -------------------------------
    # Top-Left: Original feed
    # -------------------------------
    top_left = small.copy()

    # -------------------------------
    # Top-Right: Vertically flipped
    # -------------------------------
    top_right = cv2.flip(small, 0)

    # -------------------------------
    # Bottom-Left: HSV feed
    # -------------------------------
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    bottom_left = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # -------------------------------
    # Bottom-Right: Red channel only
    # -------------------------------
    bottom_right = np.zeros_like(small)
    bottom_right[:, :, 2] = small[:, :, 2]

    # Create top and bottom rows
    top_row = np.hstack((top_left, top_right))
    bottom_row = np.hstack((bottom_left, bottom_right))

    # Combine into final frame
    final_frame = np.vstack((top_row, bottom_row))

    # Display
    cv2.imshow("Webcam Multi-View", final_frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()