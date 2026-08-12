import cv2
import numpy as np
img=np.ones((500,500,3),dtype=np.uint8)*255
cv2.circle(img,(250,250),100,(0,0,255),3)
cv2.imshow("Circle",img)
cv2.waitKey(0)
