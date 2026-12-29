import cv2
import matplotlib.pyplot as plt

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    # Separate colour channels
    blue, green, red = cv2.split(img)

    # Display individual channels
    cv2.imshow("Red Channel", red)
    cv2.imshow("Green Channel", green)
    cv2.imshow("Blue Channel", blue)

    # Plot histograms
    plt.figure(figsize=(10, 7))

    plt.subplot(3, 1, 1)
    plt.hist(red.ravel(), 256, [0, 256])
    plt.title("Red Channel Histogram")

    plt.subplot(3, 1, 2)
    plt.hist(green.ravel(), 256, [0, 256])
    plt.title("Green Channel Histogram")

    plt.subplot(3, 1, 3)
    plt.hist(blue.ravel(), 256, [0, 256])
    plt.title("Blue Channel Histogram")

    plt.tight_layout()
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()
