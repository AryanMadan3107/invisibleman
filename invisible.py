import cv2
import numpy as np
import time

rawvid=cv2.VideoCapture("Lesson 7/video/video.mp4")
time.sleep(1)

count=0

background=0

for i in range(60):
    returnval,background=rawvid.read()
    if returnval==False:
        continue

background=np.flip(background,axis=1)

while(rawvid.isOpened()):
    returnval,img=rawvid.read()
    if not returnval:
        break
    count+=1
    img=np.flip(img,axis=1)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lowerred=np.array([100,40,40])
    upperred=np.array([100,255,255])
    mask1=cv2.inRange(hsv,lowerred,upperred)
    lowerred=np.array([155,40,40])
    upperred=np.array([180,255,255])
    mask2=cv2.inRange(hsv,lowerred,upperred)
    mask1=mask1+mask2
    mask1=cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones((3,3),np.uint8),iterations=2)
    mask1=cv2.dilate(mask1,np.ones((3,3),np.uint8),iterations=1)
    mask2=cv2.bitwise_not(mask1)
    res1=cv2.bitwise_and(background,background,mask=mask1)
    res2=cv2.bitwise_and(img,img,mask=mask2)
    finaloutput=cv2.addWeighted(res1,1,res2,1,0)
    cv2.imshow("INVISIBLE MAN",finaloutput)
    k=cv2.waitKey(10)
    if k==27:
        break