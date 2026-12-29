import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    height, width = img.shape[:2]

    new_width = width * 2
    new_height = height * 2

    # Nearest Neighbour Interpolation
    nearest = cv2.resize(img, (new_width, new_height),
                         interpolation=cv2.INTER_NEAREST)

    # Bilinear Interpolation
    bilinear = cv2.resize(img, (new_width, new_height),
                          interpolation=cv2.INTER_LINEAR)

    # Bicubic Interpolation
    bicubic = cv2.resize(img, (new_width, new_height),
                         interpolation=cv2.INTER_CUBIC)

    # Display Images
    cv2.imshow("Original Image", img)
    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear", bilinear)
    cv2.imshow("Bicubic", bicubic)

    # Save Images
    cv2.imwrite("nearest.jpg", nearest)
    cv2.imwrite("bilinear.jpg", bilinear)
    cv2.imwrite("bicubic.jpg", bicubic)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
