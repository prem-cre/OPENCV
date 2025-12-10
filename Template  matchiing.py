# import cv2
# import numpy as np
#
# img = cv2.imread('people.png')
# gry = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#
# img1 = cv2.imread('demo.png')
# gry1 = cv2.cvtColor(img1,cv2.COLOR_BGR2GRAY)
# # print(gry1.shape)
#
# # to reverse the order
# w,h = gry.shape[::-1]                 #  or
# # w,h = gry.shape[1],gry1.shape[0]
#
# res = cv2.matchTemplate(gry,gry1,cv2.TM_CCORR_NORMED)
# res= cv2.resize(res,(600,600))
# thr = 0.95
#
# l = np.where(res>=thr)
#
# for i in zip(*l[::-1]):
#     cv2.rectangle(img,i,(i[0]+h,i[0]+w),(0,0,255),2)
#
# cv2.imshow('image', res)
# cv2.imshow('prem',img)
# cv2.imshow('prem1',img1)
# k = cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
import numpy as np
#
# img = cv2.imread('people.png')
# gry = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#
# img1 = cv2.imread('demo.png')
# gry1 = cv2.cvtColor(img1,cv2.COLOR_BGR2GRAY)
# # print(gry1.shape)
#
# # to reverse the order
# w,h = gry.shape[::-1]                 #  or
# # w,h = gry.shape[1],gry1.shape[0]
#
# res = cv2.matchTemplate(gry,gry1,cv2.TM_CCORR_NORMED)
# res= cv2.resize(res,(600,600))
# thr = 0.95
#
# l = np.where(res>=thr)
#
# for i in zip(*l[::-1]):
#     cv2.rectangle(img,i,(i[0]+h,i[0]+w),(0,0,255),2)
#
# cv2.imshow('image', res)
# cv2.imshow('prem',img)
# cv2.imshow('prem1',img1)
# k = cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
import numpy as np

# Read and convert images to grayscale
img = cv2.imread('people.png')
gry = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

img1 = cv2.imread('demo.png')
gry1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)

# Get the dimensions of the template
w,h = gry1.shape[::-1]

# Perform template matching
res = cv2.matchTemplate(gry,gry1,cv2.TM_CCOEFF_NORMED)
res = cv2.resize(res, (600, 600))
print(res)

# Set a lower threshold value
thr = 0.8

# (setting right w and h value bring a right rectangle on the right face)
# Find locations where the result is greater than or equal to the threshold
l = np.where(res >= thr)

# Draw rectangles on the original image
for i in zip(*l[::-1]):
    cv2.rectangle(img, i, (i[0] + h, i[0] + w), (0, 0, 255), 2)

# Display the images
cv2.imshow('image', res)
cv2.imshow('prem', img)
cv2.imshow('prem1', img1)
k = cv2.waitKey(0)
cv2.destroyAllWindows()









































