import cv2
smile=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_smile.xml")
img=cv2.imread("images.jpeg")
g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
for(x,y,w,h) in smile.detectMultiScale(g,1.8,20): cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,255),2)
cv2.imshow("Smile",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
