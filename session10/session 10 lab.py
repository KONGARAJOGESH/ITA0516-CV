import cv2
import os
import matplotlib.pyplot as plt

# 1. Read the colour image
image_path = "D:\Lab\Puppy.jpeg"
img = cv2.imread(image_path, cv2.IMREAD_COLOR)

if img is None:
    raise FileNotFoundError("Image not found: " + os.path.abspath(image_path))

# 2. Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Save the grayscale image
output_path = "gray_output.png"
try:
    saved = cv2.imwrite(output_path, gray)
except cv2.error as error:
    saved = False
    print("OpenCV write error:", error)

# 4. Verify the output
if saved and os.path.exists(output_path):
    print("Image saved successfully!")
    print("File location:", os.path.abspath(output_path))
else:
    print("Image saving failed. Check the output path.")

# 5. Display the grayscale image
plt.imshow(gray, cmap="gray", vmin=0, vmax=255)
plt.title("Grayscale Image")
plt.axis("off")
plt.show()
