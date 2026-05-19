import cv2
import numpy
from PIL import Image
from util import get_limits 

text = input("Enter a BGR color separated by space : ")
color = list(map(int,text.split()))

webcam = cv2.VideoCapture(0)

while True:
    ret, frame = webcam.read()

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower, upper = get_limits(color)

    mask = cv2.inRange(hsv, lower, upper )

    mask_ =Image.fromarray(mask)

    bbox = mask_.getbbox()

    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0),2)
    
    cv2.imshow("webcam",frame)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break

webcam.release()
cv2.destroyAllWindows()