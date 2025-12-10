# one image is displayed over other image

# import cv2
#
# # Read the images
# img1 = cv2.imread('career essentials.png')
# img2 = cv2.imread('screenshot.png')
#
# # Check if the images are loaded properly
# if img1 is None:
#     print("Error: 'career essentials.png' not found or unable to load.")
# if img2 is None:
#     print("Error: 'screenshot.png' not found or unable to load.")
#
# # Resize images to the same size if they are not
# if img1.shape != img2.shape:
#     img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
#
# # Perform the weighted addition
# # new_img = cv2.addWeighted(img1, 10, img2, 10, 7)
# new_img = cv2.subtract(img1,img2)       # common colors in both
#
# # Display the resulting image
# cv2.imshow('prem', new_img)
# cv2.waitKey(0)  # Wait for a key press to close the window
# cv2.destroyAllWindows()

import cv2
import numpy as np

# Read the images
img1 = cv2.imread('opencv1.png')
img2 = cv2.imread('opencv2.png')

img1 = cv2.resize(img1,(500,500))
img2 = cv2.resize(img2,(500,500))
new = cv2.bitwise_and(img2,img1)        # use or , xor,not

h = np.hstack((img1,img2,new))
cv2.imshow('prem',h)
cv2.waitKey(0)  # Wait for a key press to close the window
cv2.destroyAllWindows()
































