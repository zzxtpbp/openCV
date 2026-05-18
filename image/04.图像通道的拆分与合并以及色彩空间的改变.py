import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
test1=cv.imread("test1.jpg")
plt.imshow(test1[:,:,::-1])
plt.show()
#通道的拆分
b,g,r = cv.split(test1)
plt.imshow(b,cmap=plt.cm.gray)
plt.show()
img2=cv.merge((b,g,r))
plt.imshow(img2[:,:,::-1])
#色彩空间的改变
# gray=cv.cvtColor(test1,cv.COLOR_BGR2GRAY)
# plt.imshow(gray,camp=plt.cm.gray)
# plt.show()
HSV=cv.cvtColor(test1,cv.COLOR_BGR2HSV)
plt.imshow(HSV[:,:,::-1])
plt.show()