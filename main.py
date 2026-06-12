import cv2 
import numpy as np 

cap=cv2.VideoCapture(0)

color_name="Blue"
color_code=(255,0,0)


lower=np.array([100,150,50])
upper=np.array([130,255,255])

color="blue"
               
while True: 
    ret,frame=cap.read() 
    frame=cv2.flip(frame,1)
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

    if color=="red":
        lower1=np.array([0,150,50])
        upper1=np.array([10,255,255])
        lower2=np.array([170,150,50])
        upper2=np.array([180,255,255])
        mask1=cv2.inRange(hsv,lower1,upper1)
        mask2=cv2.inRange(hsv,lower2,upper2)
        mask=cv2.bitwise_or(mask1,mask2)
    elif color=="green":
        lower=np.array([40,50,50])
        upper=np.array([70,255,255])  
        mask=cv2.inRange(hsv,lower,upper)
    elif color=="blue":
        lower=np.array([100,150,50])
        upper=np.array([130,255,255])
        mask=cv2.inRange(hsv,lower,upper)

    result=cv2.bitwise_and(frame,frame,mask=mask)


    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(frame,contours,-1,(0,255,0),2)

    cv2.putText(frame, f"Tracking: {color_name}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,0.8,(color_code),2)

    for i in contours: 
        if cv2.contourArea(i)>500:
            M=cv2.moments(i)
            if M["m00"]!=0: 
                cx=int(M["m10"]/M["m00"])
                cy=int(M["m01"]/M["m00"])
                cv2.circle(frame,(cx,cy),5,(0,0,255),-1)
                cv2.putText(frame, f"X:{cx} Y:{cy}", (cx+10, cy), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2)

    cv2.imshow("Webcam",frame)

    key=cv2.waitKey(1) & 0xFF
    if key==ord('q'):
        break 
    elif key==ord('r'):
        color="red"
        color_name="Red"
        color_code=(0,0,255)
    elif key==ord('g'):
        color="green"
        color_name="Green"
        color_code=(0,255,0)
    elif key==ord('b'):
        color="blue"
        color_name="Blue"
        color_code=(255,0,0)

cap.release() 
cap.destroyAllWindows() 
