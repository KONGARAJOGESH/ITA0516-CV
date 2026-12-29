import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    # Get original dimensions
    height, width = img.shape[:2]

    print("Original Image Dimensions")
    print("Width:", width)
    print("Height:", height)

    # Rotate image by 180 degrees
    rotated = cv2.rotate(img, cv2.ROTATE_180)

    # Get rotated image dimensions
    new_height, new_width = rotated.shape[:2]

    print("\nRotated Image Dimensions")
    print("Width:", new_width)
    print("Height:", new_height)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("180 Degree Rotated Image", rotated)

    # Save rotated image
    cv2.imwrite("rotated_180.jpg", rotated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
