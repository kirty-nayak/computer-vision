import cv2

# Load image
image = cv2.imread("Assets/Screenshot 2026-06-11 083124.png")

# Check if image loaded successfully
if image is None:
    print("Error: Could not load image.")
    exit()

# Get image dimensions
height, width, channels = image.shape

# Calculate total pixels
total_pixels = height * width

print("Image Information")
print("-----------------")
print("Width:", width)
print("Height:", height)
print("Channels:", channels)
print("Total Pixels:", total_pixels)

# Apply Noise Removal

# Method 3: Advanced OpenCV Denoising
advanced_denoised = cv2.fastNlMeansDenoisingColored(
    image,
    None,
    15,
    15,
    7,
    21
)

# Save denoised image
cv2.imwrite("denoised_image.png", advanced_denoised)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Advanced Denoised Image", advanced_denoised)

cv2.waitKey(0)
cv2.destroyAllWindows()