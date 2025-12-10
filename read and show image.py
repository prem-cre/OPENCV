import cv2

# img = cv2.imread('screenshot.png')
# cv2.imshow('Prems screenschot',img)
# cv2.imshow('Prems screenschot123',img)
# cv2.waitKey(0)                  # if 0 except we press any key that wont be removed from screen
# # cv2.destroyAllWindows()     # all windows close
# cv2.destroyWindow('Prems screenschot')             #only mentioned windows get closed


#   SHOWING MULTIPLE IMAGES AND SLIDES

import cv2
import numpy as np

# img = cv2.imread('screenshot.png')
# re_img= cv2.resize(img,(500,700))
# cv2.imshow('Prems screenschot',img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()     # all windows close

# v = np.array([[1,2,1,2],[1,2,1,2]])
# print(v)
# d  = np.stack((v,v))            #combines matrixes
# print(d)

# img = cv2.imread('screenshot.png')
# print(img)          # RGB COLOUR MATRIX

# import cv2
# import numpy as np
#
# # Read the image
# img = cv2.imread('career essentials.png')
#
# # Resize the image
# re_img = cv2.resize(img, (600, 700))
#
# # Stack the resized image
# h = np.hstack((re_img, re_img))                 # hstack horizontally and v vertically
# v = np.vstack((h,h))                 # hstack horizontally and v vertically
# # Display the stacked image
# cv2.imshow('Prems screenshot', v)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import os
# list_name = os.listdir(r'C:\Users\PREM KUMAR\Pictures\Screenshots')
# print(list_name)
#
# for name in list_name:
#     # path = 'C:\Users\PREM KUMAR\\Pictures'
#     image_path = r'C:\Users\PREM KUMAR\Pictures\Camera Roll\screenshot.png'
#
#     img_name = image_path + '\\' + name
#     img = cv2.imread(img_name)
#     img = cv2.resize(img, (500, 600))
#     cv2.imshow('prem',img)
#     cv2.waitKey(5000)
# cv2.destroyAllWindows()

#       TEXTING OVER A IMAGE

# import cv2
#
# # Load the image
# re_img = cv2.imread('screenshot.png')
# if re_img is None:
#     print("Error: Image not found.")
# else:
#     # Resize the image
#     re_img = cv2.resize(re_img, (500, 700))
#
#     # Parameters for putting text on the image
#     text = 'prem'
#     org = (50, 50)  # Distance of text from the top edge
    # fontFace = cv2.FONT_HERSHEY_DUPLEX
    # fontScale = 3
    # color = (0, 0, 255)  # BGR color
    # thickness = 3
    # linetype = cv2.LINE_8
    #
    # # Put text on the image
    # cv2.putText(img=re_img, text=text, org=org, fontFace=fontFace, fontScale=fontScale, color=color, thickness=thickness, lineType=linetype)
    #
    # # Display the image
    # cv2.imshow('Prems screenshot', re_img)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()  # Close all windows

    #   LINES AND RECTANGLES ON FACES
# CIRCLES AND ELLIPES

# import cv2
# old_img = cv2.imread('career essentials.png')
# old_img = cv2.resize(old_img,(600,700))
#
# # new_img = cv2.line(img=old_img,pt1=(150,190),pt2=(360,170),color=(0,255,0),thickness=4,lineType=4)
# # new_img = cv2.rectangle(img=old_img,pt1=(150,190),pt2=(360,170),color=(0,255,0),thickness=4,lineType=4)
# # new_img = cv2.circle(img=old_img,center=(270,200),radius=100,color=(0,0,255),thickness=4,lineType=16)
# new_img = cv2.ellipse(img=old_img,center=(270,200),axes=(9,120),angle=30,startAngle=0,endAngle=360,
#                      color=(0,0,255),thickness=4,lineType=16)
#
# cv2.imshow('wscube',new_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#
        # POLYGON
# import cv2
# import numpy as np
#
# old_img = cv2.imread('career essentials.png')
# old_img = cv2.resize(old_img,(600,700))
#
# new_img = cv2.polylines(img=old_img,pts=[np.array([[100,400],[150,300],[300,400],[300,600],[100,600]])],isClosed=True,
#                         color=(0,255,0),thickness=4,lineType=16)
#
# cv2.imshow('Prems screenshot', new_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()  # Close all windows


# IMAGE RESIZE
# import cv2
# # Read the images
# img = cv2.imread('screenshot.png')
# re_img = cv2.resize(img,(600,600))
#
#
# cv2.imshow('prem',re_img)
# cv2.imshow('prem1',img)
# cv2.waitKey(0)  # Wait for a key press to close the window
# cv2.destroyAllWindows()

# FACE EDGE DETECTION
# import cv2
# # Read the images
# img = cv2.imread('screenshot.png')
#
# img = cv2.resize(img,(500,500))
# print(img.shape)
# new_img = cv2.Canny(img,50,50,apertureSize=3,L2gradient=True)   #L2 gives sketch of background things
# print(new_img.shape)
#
# cv2.imshow('prem',new_img)      # prints corners
# # cv2.imshow('prem',img)
# cv2.waitKey(0)  # Wait for a key press to close the window
# cv2.destroyAllWindows()


# import cv2
# import numpy as np
#
# img = cv2.imread('screenshot.png')
# img = cv2.resize(img,(600,600))
#
# img1 = cv2.copyMakeBorder(img,20,20,20,20,cv2.BORDER_CONSTANT,None,value=2)
# img1 = cv2.resize(img1,(600,600))
#
# h = np.hstack((img,img1))
# cv2.imshow('prem',h)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


                    # PYRAMIDAL pyr (ALT. OF RESIZE)
# import cv2
# img = cv2.imread('screenshot.png')
# print(img.shape)
# # new = cv2.pyrDown(img)
# new = cv2.pyrUp(img)
# print(new.shape)
# cv2.imshow('prem',img)
# cv2.imshow('prem1',new)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

                # IMAGE TRANSLATION
# import cv2
# import numpy as np
#
# img = cv2.imread('screenshot.png')
# img = cv2.resize(img,(600,600))
# m = np.float32([[1,0,100],[0,1,50]])
# new = cv2.warpAffine(img,m,(600,600))
#
# cv2.imshow('prem',img)
# cv2.imshow('prem1',new)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

                    # CVT COLOUR

import cv2
import numpy as np

img = cv2.imread('screenshot.png')
img = cv2.resize(img,(600,600))
#
# new = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)          # try other color filters
#
# cv2.imshow('prem',img)
# cv2.imshow('prem1',new)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

                        # CROPPING A IMAGE
# import cv2
# import numpy as np
#
# img = cv2.imread('screenshot.png')
# img = cv2.resize(img,(600,600))
# print(img.shape)
# # img[y1:y2,x1:x2]
# crop = img[120:180,200:400]
#
# cv2.imshow('prem',img)
# cv2.imshow('prem1',crop)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

            #   REGION OF INTEREST (REPEATING A PART OF IMAGE)

# import cv2
# import numpy as np
#
# img = cv2.imread('screenshot.png')
# img = cv2.resize(img,(600,600))
#
# crop = img[53:237,280:406]
#
# img[53:237,406:526]   =crop        #right                                     # 406-280=126 then adding 126 to 406 for second forward image
# img[53:237,526:646] = crop      #right
# img[53:237,166:286] = crop     #left
# img[53:237,46:166]  = crop      #left
#
# cv2.imshow('prem',img)
# cv2.imshow('prem1',crop)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

            #   PERSPECTIVE TRANSFOMATION
import cv2
import numpy as np
import matplotlib.pyplot as plt

# blank_w = np.ones((500,500,3),np.uint8)*255
# blank_b = np.zeros((500,500,3),np.uint8)*255
#
# # hist = cv2.calcHist([blank_w],[0],None,[256],[0,256])
# hist = cv2.calcHist([blank_b],[0],None,[256],[0,256])
# plt.plot(hist)
# plt.show()
# cv2.imshow('prem',blank_w)
# cv2.imshow('prem1',blank_b)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# img = cv2.imread('screenshot.png')
# b,g,r = cv2.split(img)
# hist1 = cv2.calcHist([img],[0],None,[256],[0,256])
# hist2 = cv2.calcHist([b],[0],None,[256],[0,256])
# hist3 = cv2.calcHist([g],[0],None,[256],[0,256])
# hist4 = cv2.calcHist([r],[0],None,[256],[0,256])
#
# plt.subplot(3,1,1)
# plt.plot(hist1)
# plt.subplot(3,1,2)
# plt.plot(hist2)
# plt.subplot(3,1,3)
# plt.plot(hist3)
# plt.show()
# cv2.imshow('prem',img)
# cv2.imshow('prem12',b)
# cv2.imshow('prem1',g)
# cv2.imshow('prem3',r)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# img = cv2.imread('screenshot.png')
# b,g,r = cv2.split(img)

# plt.hist(b.ravel(),255,(0,255))
# plt.hist(g.ravel(),255,(0,255))
# plt.hist(r.ravel(),255,(0,255))
# plt.show()
# cv2.imshow('prem',img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

                                #   COUNTOR LINE DETECTION(EDGES)

img = cv2.imread('screenshot.png')
cv2.resize(img,(700,700))
img1 = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

r,th = cv2.threshold(img1,100,255,cv2.THRESH_BINARY)
c,h = cv2.findContours(th,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

new_img = cv2.drawContours(img,c,-1,(255,0,0),2)

cv2.imshow('pr',new_img)
cv2.imshow('prem',img1)
cv2.imshow('prem12',th)
cv2.waitKey(0)
cv2.destroyAllWindows()



















































