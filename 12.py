import cv2
image = cv2.imread("images.jpeg")
if image is None:
    print("Error: Image not found!")
    exit()

rotated_image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

cv2.imshow("Original Image", image)
cv2.imshow("Rotated Image", rotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()