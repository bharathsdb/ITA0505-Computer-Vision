import cv2
cap=cv2.VideoCapture("video.mp4")
frames=[]
while True:
 r,f=cap.read()
 if not r: break
 frames.append(f)
cap.release()
h,w=frames[0].shape[:2]
out=cv2.VideoWriter("reverse.mp4",cv2.VideoWriter_fourcc(*"mp4v"),30,(w,h))
for f in reversed(frames): out.write(f)
out.release()
