
from src.preprocessing import (
    load_image,
    convert_to_grayscale,
    resize_image,
    remove_noise,
    apply_threshold
)

# Load image
image = load_image("dataset/sample.png")

# Resize image
resized = resize_image(image, width=1200)

# Convert to grayscale
gray = convert_to_grayscale(resized)

# Remove noise
denoised = remove_noise(
    gray,
    method="median",
    kernel_size=3
)

# Apply thresholding
processed = apply_threshold(
    denoised,
    method="otsu"
)

# Save processed image
import cv2

cv2.imwrite("outputs/processed_image.png", processed)

print("Image preprocessing completed successfully!")
