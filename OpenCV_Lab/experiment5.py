import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    # Convert colour image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display images
    cv2.imshow("Original Colour Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Save grayscale image
    cv2.imwrite("grayscale.jpg", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
