import cv2

image = cv2.imread("images.jpeg")

if image is None:
    print("Error: Image not found!")
    exit()

roi = image[50:200, 50:200]

image[220:370, 220:370] = roi

cv2.imshow("ROI", roi)
cv2.imshow("Image", image)

cv2.waitKey(0)
cv2.destroyAllWindows()