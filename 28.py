import cv2
car=cv2.CascadeClassifier("cars.xml")
cap=cv2.VideoCapture("video.mp4")
while True:
 r,f=cap.read()
 if not r: break
 g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
 for(x,y,w,h) in car.detectMultiScale(g,1.1,2): cv2.rectangle(f,(x,y),(x+w,y+h),(0,255,0),2)
 cv2.imshow("Vehicles",f)
 if cv2.waitKey(30)==27: break
cap.release();cv2.destroyAllWindows()
