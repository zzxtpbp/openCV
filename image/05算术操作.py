import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
chuang=cv.imread("test2.jpg")
plt.imshow(chuang[:,:,::-1])
can=cv.imread("test3.jpg")
plt.imshow(can[:,:,::-1])
img1=cv.add(chuang,can)
plt.imshow(img1[:,:,::-1])
plt.show()
#图像的加法
img2=chuang+can
plt.imshow(img2[:,:,::-1])
plt.show()
#图像的混合
img3=cv.addWeighted(chuang,0.3,can,0.7,0)
plt.imshow(img3[:,:,::-1])
plt.show()