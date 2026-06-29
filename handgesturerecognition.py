import cv2
import mediapipe as mp
import time
import handtrackingmodule as htm

cap = cv2.VideoCapture(0)
pTime = 0
cTime = 0
detector = htm.handDetector(min_detect_confidence=.75)
tipIds=[4,8,12,16,20]
while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList=detector.findPosition(img)
    if len(lmList)!=0:
        fingers=[]
        #Thumb
        if lmList[tipIds[0]][1] < lmList[tipIds[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)
        for id in range(1,5):
            if lmList[tipIds[id]][2] < lmList[tipIds[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        #print(fingers)
        print(fingers.count(1))
        cv2.rectangle(img,(10,100),(200,140),(0,255,0),cv2.FILLED,)
        cv2.putText(img, "Count : "+str(fingers.count(1)), (30, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, "fps : "+str(int(fps)), (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
    cv2.imshow("Image", img)
    cv2.waitKey(1)