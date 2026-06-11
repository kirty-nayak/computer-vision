import cv2

# Open webcam
cap = cv2.VideoCapture(0)

# Initial kernel size (must be odd)
kernel_size = 3

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian Blur
    blurred = cv2.GaussianBlur(
        gray,
        (kernel_size, kernel_size),
        0
    )

    # Canny Edge Detection
    edges = cv2.Canny(blurred, 100, 200)

    # Display kernel size on screen
    cv2.putText(
        edges,
        f"Blur Kernel: {kernel_size}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        255,
        2
    )

    cv2.imshow("Dynamic Blur + Canny Edge Detector", edges)

    key = cv2.waitKey(1) & 0xFF

    # W -> More blur (softer edges)
    if key == ord('w'):
        kernel_size += 2

    # S -> Less blur (sharper edges)
    elif key == ord('s'):
        if kernel_size > 3:
            kernel_size -= 2

    # Q -> Quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()