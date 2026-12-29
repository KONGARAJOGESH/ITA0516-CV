import cv2
import os

print("Current Folder:", os.getcwd())

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found. Check image path.")
else:
    print("Image loaded successfully!")

    cv2.imshow("Original Image", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
