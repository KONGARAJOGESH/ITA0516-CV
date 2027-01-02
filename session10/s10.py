import cv2
import os
import matplotlib.pyplot as plt

# 1. Read the colour image
image_path = "input.jpg"
img = cv2.imread(image_path, cv2.IMREAD_COLOR)

if img is None:
    raise FileNotFoundError("Image not found: " + os.path.abspath(image_path))

# 2. Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Save the grayscale image
output_path = "grayscale.jpg"
cv2.imwrite(output_path, gray)

# 4. Verify the output
print("Image saved successfully!")
print("File location:", os.path.abspath(output_path))

# 5. Display the grayscale image
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")
plt.show()
