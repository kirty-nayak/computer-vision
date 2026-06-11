import cv2
import time

# Open webcam
cap = cv2.VideoCapture(0)

# Variables for FPS calculation
prev_time = 0
img_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to access webcam")
        break

    # Calculate FPS
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

    # Display FPS on frame
    cv2.putText(frame,
                f"FPS: {int(fps)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    # Show webcam feed
    cv2.imshow("Webcam Feed", frame)

    key = cv2.waitKey(1) & 0xFF

    # Save image when 's' is pressed
    if key == ord('s'):
        filename = f"image_{img_count}.png"
        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")
        img_count += 1

    # Quit when 'q' is pressed
    elif key == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
