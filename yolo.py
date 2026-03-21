import cv2
import torch
import numpy as np
import time
points=[]
def POINTS(event, x, y, flags, param):
    if event == cv2.EVENT_MOUSEMOVE :  
        colorsBGR = [x, y]
        print(colorsBGR)
        

cv2.namedWindow('FRAME')
cv2.setMouseCallback('FRAME', POINTS)            
    
          
slot_array = [(13, 165),
 (61, 167),
 (119, 167),
 (178, 164),
 (242, 158),
 (306, 152),
 (373, 144),
#  (437, 138),
#  (496, 129),
#  (552, 119),
#  (605, 114),
#  (651, 105),
#  (694, 94),
#  (854, 68),
#  (883, 62),
#  (906, 59),
 (931, 55)]

model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)

cap=cv2.VideoCapture('carPark.mp4')
count=0



pTime=0
while True:
    ret,frame=cap.read()
    if not ret:
        break

    frame=cv2.resize(frame,(1020,600)) 
    # frame = frame[frame.shape[0]//2:frame.shape[0]-70 , :]
    results=model(frame, device="mps")
    for index, row in results.pandas().xyxy[0].iterrows():
        x1 = int(row['xmin'])
        y1 = int(row['ymin'])
        x2 = int(row['xmax'])
        y2 = int(row['ymax'])
        d=(row['name'])
        cx=int(x1+x2)//2
        cy=int(y1+y2)//2

        for x,y in (slot_array):
            
            if 'car' in d:
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,0,255),2)
                cv2.putText(frame,str(d),(x1,y1),cv2.FONT_HERSHEY_PLAIN,2,(255,0,0),1)
             


    cTime = time.time()
    fps =1/(cTime-pTime)
    pTime=cTime
    cv2.putText(frame,f'FPS : {(int(fps))}',(20,50),cv2.FONT_HERSHEY_PLAIN,2,(255,0,0),2)

    # for x,y in (slot_array):
        # cv2.putText(frame,str(slot_array.index((x,y))),(x-8,y+10),cv2.FONT_HERSHEY_PLAIN,2,(0,255,0),1)
        


    cv2.imshow("FRAME",frame)
    cv2.setMouseCallback("FRAME",POINTS)
   

    if cv2.waitKey(1)&0xFF==27:
        break
cap.release()
cv2.destroyAllWindows()

