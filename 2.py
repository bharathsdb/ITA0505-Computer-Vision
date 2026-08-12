import cv2
import os

img_path = os.path.join(os.path.dirname(__file__), "images.jpeg")
img = cv2.imread(img_path)

if img is None:
    print(f"Error: Could not load image from {img_path}")
else:
    blur = cv2.GaussianBlur(img, (15, 15), 0)
    cv2.imshow("Image", blur)
    cv2.waitKey(0)
    cv2.destroyAllWindows()