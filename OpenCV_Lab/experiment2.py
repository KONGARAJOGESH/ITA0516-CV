import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("Image not found")
else:
    print("Select a rectangular region")

    roi = cv2.selectROI("Select ROI", img)

    x, y, w, h = roi

    cropped = img[y:y+h, x:x+w].copy()

    paste_x = 50
    paste_y = 50

    img[paste_y:paste_y+h, paste_x:paste_x+w] = cropped

    cv2.imshow("Final Image", img)

    cv2.imwrite("roi_result.jpg", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
