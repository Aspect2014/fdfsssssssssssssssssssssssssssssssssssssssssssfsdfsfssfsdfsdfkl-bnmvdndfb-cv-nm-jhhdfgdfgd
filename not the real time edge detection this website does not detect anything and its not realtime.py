import cv2
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")

cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("errrrrrrrrrrrrrrrrrror")
    exit()
while True:
    ret,frame=cap.read()
    if not ret:
        print("error")
        break
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray,scaleFactor=1.1, minNeighbors=5,minSize=(30,30))
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,67,90),10)
    cv2.imshow("face detection-press Q to QUIT like a failure",frame)
    if cv2.waitKey(1)&0xff==ord("q"):
        break
cap.release()
cv2.destroyAllWindows()