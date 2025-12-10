import cv2
import numpy as np

img = cv2.imread('screenshot.png')
print(img.shape)

mask = np.zeros(img.shape[:2],np.uint8)
bmask= np.zeros((1,65),np.float64)*255                                   # background making
fmask= np.zeros((1,65),np.float64)*255                                   # forward making

r =[245,247,245,247]
cv2.grabCut(img,mask,r,bmask,fmask,10,cv2.GC_INIT_WITH_RECT)

mask2 = np.where((mask==2)|(mask ==0),0,1).astype('uint8')
img = img*mask2[:,:,np.newaxis]

cv2.imshow('prem',img)
cv2.waitKey(0)
cv2.destroyAllWindows()



































