import cv2
import numpy as np
image=cv2.imread("images.jpeg")
kernel=np.ones((5,5),np.uint8)
out=cv2.morphologyEx(image,cv2.MORPH_TOPHAT,kernel)
cv2.imshow("Top Hat",out)
cv2.waitKey(0)
cv2.destroyAllWindows()
