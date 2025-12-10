#  COUNTOR ON LIVE VIDEO
import numpy as np
# import cv2
#
# def nothing(x):
#     pass
#
# cv2.namedWindow('prem')
# cv2.createTrackbar('th','prem',0,255,nothing)
#
# cv2.createTrackbar('lb','prem',0,255,nothing)   # low blue
# cv2.createTrackbar('lg','prem',0,255,nothing)
# cv2.createTrackbar('lr','prem',0,255,nothing)
#
# cv2.createTrackbar('hb','prem',255,255,nothing)       # high blue
# cv2.createTrackbar('hg','prem',255,255,nothing)
# cv2.createTrackbar('hr','prem',255,255,nothing)
#
# cap = cv2.VideoCapture(0)
# while cap.isOpened():
#     ret, frame = cap.read()
#     if ret == True:

        # thr = cv2.getTrackbarPos('th','prem')
        #
        # LB = cv2.getTrackbarPos('lb','prem')
        # LG = cv2.getTrackbarPos('lg','prem')
        # LR = cv2.getTrackbarPos('lr','prem')
        #
        # HB = cv2.getTrackbarPos('hb','prem')
        # HG = cv2.getTrackbarPos('hg','prem')
        # HR = cv2.getTrackbarPos('hr','prem')
        #
        # lower = np.array([LB,LG,LR])
        # upper = np.array([HB,HG,HR])
        #
        # # Resize and flip the frame
        # frame = cv2.resize(frame, (600, 600))
        # frame = cv2.flip(frame, 1)  # 0 means rotating in x-axis, 1 is y-axis, and -1 is for both axes
        # hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
        # m = cv2.inRange(hsv,lower,upper)
        # res = cv2.bitwise_and(frame,frame,mask=m)
        # fr = cv2.bitwise_not(res)
        #
        # thi = cv2.threshold(m,thr,255,cv2.THRESH_BINARY)
        # cnt,hr = cv2.findContours(thi,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
        #
        # cv2.drawContours(frame,cnt,-1,(255,0,0),2)
        #
        #
        #
        #
        # # cv2.imshow('hsv',hsv)
        # cv2.imshow('thr',thi)
        # cv2.imshow('mask',m)
        # cv2.imshow('prem', frame)
        # if cv2.waitKey(25) & 0xFF == ord('p'):
        #     break
#     else:
#         break
# cap.release()
# cv2.destroyAllWindows()

import numpy as np
import cv2

def nothing(x):
    pass

cv2.namedWindow('prem')
cv2.createTrackbar('th', 'prem', 0, 255, nothing)

cv2.createTrackbar('lb', 'prem', 0, 255, nothing)   # low blue
cv2.createTrackbar('lg', 'prem', 0, 255, nothing)
cv2.createTrackbar('lr', 'prem', 0, 255, nothing)

cv2.createTrackbar('hb', 'prem', 255, 255, nothing)       # high blue
cv2.createTrackbar('hg', 'prem', 255, 255, nothing)
cv2.createTrackbar('hr', 'prem', 255, 255, nothing)

cap = cv2.VideoCapture(0)
while cap.isOpened():
    ret, frame = cap.read()
    if ret:

        thr = cv2.getTrackbarPos('th', 'prem')

        LB = cv2.getTrackbarPos('lb', 'prem')
        LG = cv2.getTrackbarPos('lg', 'prem')
        LR = cv2.getTrackbarPos('lr', 'prem')

        HB = cv2.getTrackbarPos('hb', 'prem')
        HG = cv2.getTrackbarPos('hg', 'prem')
        HR = cv2.getTrackbarPos('hr', 'prem')

        lower = np.array([LB, LG, LR])
        upper = np.array([HB, HG, HR])

        # Resize and flip the frame
        frame = cv2.resize(frame, (600, 600))
        frame = cv2.flip(frame, 1)  # 0 means rotating in x-axis, 1 is y-axis, and -1 is for both axes
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower, upper)
        res = cv2.bitwise_and(frame, frame, mask=mask)
        fr = cv2.bitwise_not(res)

        _, thresholded = cv2.threshold(mask, thr, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresholded, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        cv2.drawContours(frame, contours, -1, (255, 0, 0), 2)

        # cv2.imshow('hsv', hsv)
        cv2.imshow('thr', thresholded)
        cv2.imshow('mask', mask)
        cv2.imshow('prem', frame)
        if cv2.waitKey(25) & 0xFF == ord('p'):
            break
    else:
        break
cap.release()
cv2.destroyAllWindows()


















































































