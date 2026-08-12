import cv2
img=cv2.imread("images.jpeg")
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
mask=cv2.inRange(hsv,(35,40,40),(85,255,255))
res=cv2.bitwise_and(img,img,mask=cv2.bitwise_not(mask))
cv2.imshow("Background Removed",res)
cv2.waitKey(0)
