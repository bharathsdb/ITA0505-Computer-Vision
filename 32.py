import cv2
import numpy as np
w=int(input("Width: "))
h=int(input("Height: "))
img=np.ones((h,w,3),dtype=np.uint8)*255
s=100
img[0:s,0:s]=(0,0,0)
img[0:s,w-s:w]=(255,0,0)
img[h-s:h,0:s]=(0,255,0)
img[h-s:h,w-s:w]=(0,0,255)
cv2.imshow("Boxes",img)
cv2.waitKey(0)
