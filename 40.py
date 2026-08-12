import cv2
import pytesseract
cap=cv2.VideoCapture("video.mp4")
while True:
 r,f=cap.read()
 if not r: break
 text=pytesseract.image_to_string(f)
 print(text)
 cv2.imshow("Video",f)
 if cv2.waitKey(30)==27: break
cap.release();cv2.destroyAllWindows()
