import cv2

# Read image
img = cv2.imread("Assets/Screenshot 2026-06-11 085106.png")

# Split channels (OpenCV uses BGR)
b, g, r = cv2.split(img)

# Display channels
cv2.imshow("Blue Channel", b)
cv2.imshow("Green Channel", g)
cv2.imshow("Red Channel", r)

# Remove Green channel
g_removed = g * 0

# Merge remaining channels (Blue + Red)
merged = cv2.merge((b, g_removed, r))

# Display merged image
cv2.imshow("Merged without Green", merged)

# Save images
cv2.imwrite("blue_channel.png", b)
cv2.imwrite("green_channel.png", g)
cv2.imwrite("red_channel.png", r)
cv2.imwrite("merged_without_green.png", merged)

cv2.waitKey(0)
cv2.destroyAllWindows()