import cv2
import numpy as np
image = cv2.imread("images.jpeg")
if image is None:
    print("Error: Image not found!")
    exit()
kernel = np.ones((3, 3), np.uint8)
dilated_image = cv2.dilate(image, kernel, iterations=1)

cv2.imshow("Original Image", image)
cv2.imshow("Dilated Image", dilated_image)

cv2.waitKey(0)

cv2.destroyAllWindows()