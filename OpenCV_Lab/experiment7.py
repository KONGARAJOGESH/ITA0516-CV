import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    # Get original image dimensions
    height, width = img.shape[:2]

    print("Original Width:", width)
    print("Original Height:", height)

    # Resize image to half dimensions
    half = cv2.resize(img, (width // 2, height // 2))

    # Resize image to double dimensions
    double = cv2.resize(img, (width * 2, height * 2))

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Half Size Image", half)
    cv2.imshow("Double Size Image", double)

    # Save images
    cv2.imwrite("half_size.jpg", half)
    cv2.imwrite("double_size.jpg", double)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
