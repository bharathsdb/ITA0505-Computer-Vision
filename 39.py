import cv2
cap=cv2.VideoCapture("video.mp4")
frames=[]
while True:
 r,f=cap.read()
 if not r: break
 frames.append(f)
cap.release()
for f in reversed(frames):
 cv2.imshow("Reverse Slow",f)
 if cv2.waitKey(100)==27: break
cv2.destroyAllWindows()
