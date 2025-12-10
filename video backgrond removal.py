#Technically, you need to extract the moving
#foreground from static background.

import numpy as np
# import cv2
# cap = cv2.VideoCapture('mixkit-young-man-and-woman-jogging-outdoors-40770-hd-ready.mp4')
#
#
# #old_algo = cv.bgsegm.createBackgroundSubtractorMOG()
# algo1 = cv2.createBackgroundSubtractorMOG2(detectShadows=True) #algo1
# algo2 = cv2.createBackgroundSubtractorKNN(detectShadows=True)  #algo2
# while True:
#     ret, frame = cap.read()
#     frame = cv2.resize(frame,(600,400))
#     if frame is None:
#         break
#     res1 = algo1.apply(frame)
#     res2 = algo2.apply(frame)
#
#
#     cv2.imshow('original', frame)
#     cv2.imshow('res1',res1)
#     cv2.imshow('res2',res2)
#
#     keyboard = cv2.waitKey(60)
#     if keyboard == 'p' or 0xFF == ord('p'):
#         break
# cap.release()
# cv2.destroyAllWindows()
#


#
# import cv2
# import numpy as np
#
# # Initialize video capture
# cap = cv2.VideoCapture('mixkit-young-man-and-woman-jogging-outdoors-40770-hd-ready.mp4')
#
# # Read the first frame
# r, f = cap.read()
# x, y, w, h = 290, 55, 250, 885
# t = (x, y, w, h)
#
# # Define the region of interest (ROI)
# roi = f[y:y+h, x:x+w]
# hsv_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
# mask = cv2.inRange(hsv_roi, np.array((0., 60., 32.)), np.array((180., 255., 255.)))
# roi_hist = cv2.calcHist([hsv_roi], [0], mask, [180], [0, 180])
# cv2.normalize(roi_hist, roi_hist, 0, 255, cv2.NORM_MINMAX)
#
# # Define the termination criteria
# term_crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)
#
# while cap.isOpened():
#     r, f = cap.read()
#     if r:
#         hsv_f = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
#         dst = cv2.calcBackProject([hsv_f], [0], roi_hist, [0, 180], 1)
#
#         # Apply meanshift to get the new location
#         ret, t = cv2.meanShift(dst, t, term_crit)
#
#         # Draw it on the image
#         x, y, w, h = t
#         img2 = cv2.rectangle(f, (x, y), (x+w, y+h), 255, 2)
#         cv2.imshow('Tracking', img2)
#
#         # Check for keyboard input
#         if cv2.waitKey(60) & 0xFF == ord('p'):
#             break
#     else:
#         break
#
# # Release the capture and destroy all windows
# cap.release()
# cv2.destroyAllWindows()




#  interactively select a Region of Interest (ROI) from the first frame of a video.
#  The primary purpose is to dynamically define a rectangular area on the video frame using the mouse
import cv2
import numpy as np

# Callback function for ROI selection
def select_roi(event, x, y, flags, param):
    global roi_selected, roi, x_start, y_start, x_end, y_end
    if event == cv2.EVENT_LBUTTONDOWN:  # Start drawing rectangle
        roi_selected = False
        x_start, y_start = x, y
    elif event == cv2.EVENT_MOUSEMOVE and x_start != -1 and not roi_selected:  # Update rectangle while moving
        x_end, y_end = x, y
    elif event == cv2.EVENT_LBUTTONUP:  # Finish drawing rectangle
        roi_selected = True
        x_end, y_end = x, y
        roi = (min(x_start, x_end), min(y_start, y_end), abs(x_end - x_start), abs(y_end - y_start))

# Initialize variables for ROI selection
roi_selected = False
roi = None
x_start, y_start, x_end, y_end = -1, -1, -1, -1

# Open the video file or camera feed
cap = cv2.VideoCapture('mixkit-young-man-and-woman-jogging-outdoors-40770-hd-ready.mp4')
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Read the first frame
ret, frame = cap.read()
if not ret:
    print("Error: Could not read the first frame.")
    cap.release()
    exit()

# Create a window and set the mouse callback function
cv2.namedWindow('Select ROI')
cv2.setMouseCallback('Select ROI', select_roi)

# Allow the user to select the ROI
while True:
    temp_frame = frame.copy()
    if x_start != -1 and not roi_selected:  # Draw rectangle dynamically
        cv2.rectangle(temp_frame, (x_start, y_start), (x_end, y_end), (255, 0, 0), 2)
    cv2.imshow('Select ROI', temp_frame)
    if roi_selected:
        break
    if cv2.waitKey(1) & 0xFF == ord('q'):  # Quit
        cap.release()
        cv2.destroyAllWindows()
        exit()

cv2.destroyWindow('Select ROI')

# Print the selected ROI for confirmation
print(f"Selected ROI: {roi}")

# Release resources
cap.release()
cv2.destroyAllWindows()
