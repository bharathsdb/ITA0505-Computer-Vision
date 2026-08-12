import cv2
image=cv2.imread("watch.jpg")
template=cv2.imread("watch_template.jpg")
res=cv2.matchTemplate(image,template,cv2.TM_CCOEFF_NORMED)
_,m,_,loc=cv2.minMaxLoc(res)
if m>0.6:
 h,w=template.shape[:2]
 cv2.rectangle(image,loc,(loc[0]+w,loc[1]+h),(0,255,0),2)
cv2.imshow("Watch Detection",image)
cv2.waitKey(0)
cv2.destroyAllWindows()
