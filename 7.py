import cv2
video = cv2.VideoCapture("video.mp4")
if not video.isOpened():
    print("Error: Cannot open video.")
    exit()
delay = 30
print("Controls:")
print("S - Slow Motion")
print("F - Fast Motion")
print("N - Normal Speed")
print("Q - Quit")
while True:
    ret, frame = video.read()
    if not ret:
        print("Video Ended")
        break
    cv2.imshow("Video Player", frame)

    key = cv2.waitKey(delay) & 0xFF

    if key == ord('s') or key == ord('S'):
        delay = 100
        print("Slow Motion")

    elif key == ord('f') or key == ord('F'):
        delay = 5
        print("Fast Motion")

    elif key == ord('n') or key == ord('N'):
        delay = 30
        print("Normal Speed")

    elif key == ord('q') or key == ord('Q'):
        print("Exiting...")
        break

video.release()
cv2.destroyAllWindows()