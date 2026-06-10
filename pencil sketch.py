import cv2

#  Use relative path - image in same folder as .py file
image_path = "input.jpg"

# Load image
img = cv2.imread(image_path)

# Check if image loaded
if img is None:
    print("❌ Error: Image not found. Check file path!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Invert image
invert = 255 - gray

# Blur the image
blur = cv2.GaussianBlur(invert, (25, 25), 0)

# Invert blurred image
inv_blur = 255 - blur

# Create sketch
sketch = cv2.divide(gray, inv_blur, scale=256.0)

# Save output in same folder
output_path = "output_sketch.png"
cv2.imwrite(output_path, sketch)

# Show result
# Show result - resized to fit screen
cv2.namedWindow("Original", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original", 800, 600)
cv2.imshow("Original", img)

cv2.namedWindow("Pencil Sketch", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Pencil Sketch", 800, 600)
cv2.imshow("Pencil Sketch", sketch)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("✅ Sketch saved at:", output_path)