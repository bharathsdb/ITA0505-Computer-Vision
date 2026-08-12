import cv2
# Read the image
image = cv2.imread("images.jpeg")
if image is None:
    print("Error: Image not found!")
    exit()

bigger_image = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)

smaller_image = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

cv2.imshow("Original Image", image)
cv2.imshow("Bigger Image", bigger_image)
cv2.imshow("Smaller Image", smaller_image)
cv2.waitKey(0)
cv2.destroyAllWindows()