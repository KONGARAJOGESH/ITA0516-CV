import cv2
import matplotlib.pyplot as plt
import os

# 1. Read the colour image
image_path = "input.jpg"
img = cv2.imread(image_path, cv2.IMREAD_COLOR)

if img is None:
    raise FileNotFoundError("Image not found: " + os.path.abspath(image_path))

# 2. Split the image into Blue, Green and Red channels
b, g, r = cv2.split(img)

# 3. Convert the original image into grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 4. Display all four images side by side
plt.figure(figsize=(12, 4))

plt.subplot(1, 4, 1)
plt.imshow(gray, cmap="gray", vmin=0, vmax=255)
plt.title("Grayscale")
plt.axis("off")

plt.subplot(1, 4, 2)
plt.imshow(b, cmap="gray", vmin=0, vmax=255)
plt.title("Blue Channel")
plt.axis("off")

plt.subplot(1, 4, 3)
plt.imshow(g, cmap="gray", vmin=0, vmax=255)
plt.title("Green Channel")
plt.axis("off")

plt.subplot(1, 4, 4)
plt.imshow(r, cmap="gray", vmin=0, vmax=255)
plt.title("Red Channel")
plt.axis("off")

plt.tight_layout()
plt.show()
