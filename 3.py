import cv2
import os

img_path = os.path.join(os.path.dirname(__file__), "images.jpeg")
img = cv2.imread(img_path)

if img is None:
    print(f"Error: Could not load image from {img_path}")
else:
    gr = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gr, (15, 15), 0)
    edges = cv2.Canny(blur, 50, 90)

    cv2.imshow("Image", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()