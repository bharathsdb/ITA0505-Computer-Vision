import cv2

image = cv2.imread("images.jpeg")

if image is None:
    print("Error: Image not found!")
    exit()

watermarked = image.copy()

cv2.putText(
    watermarked,
    "Shaik Rafiqhuddin",
    (50, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 255, 255),
    2
)

cv2.imshow("Original Image", image)
cv2.imshow("Watermarked Image", watermarked)

cv2.waitKey(0)
cv2.destroyAllWindows()