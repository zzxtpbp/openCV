import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
img=cv.imread("test4.jpg",0)
#Soble，Scharr算子检测
# x=cv.Sobel(img,cv.CV_16S,1,0)
# y=cv.Sobel(img,cv.CV_16S,0,1)
# absx=cv.convertScaleAbs(x)
# absy=cv.convertScaleAbs(y)
# res=cv.addWeighted(absx,0.5,absy,0.5,0)
# plt.figure(figsize=(10,8),dpi=100)
# plt.subplot(121),plt.imshow(img,cmap=plt.cm.gray),plt.title('Original')
# plt.xticks([]),plt.yticks([])
# plt.subplot(122),plt.imshow(res,cmap=plt.cm.gray),plt.title('Result')
# plt.xticks([]),plt.yticks([])
# plt.show()
#Laplacian算子检测
# res=cv.Laplacian(img,cv.CV_16S)
# Scale_abs=cv.convertScaleAbs(res)
# plt.figure(figsize=(10,8),dpi=100)
# plt.subplot(121),plt.imshow(img,cmap=plt.cm.gray),plt.title('Original')
# plt.xticks([]),plt.yticks([])
# plt.subplot(122),plt.imshow(Scale_abs,cmap=plt.cm.gray),plt.title('Scale')
# plt.xticks([]),plt.yticks([])
# plt.show()
#Canny检测
res=cv.Canny(img,0,100)
plt.imshow(res,cmap=plt.cm.gray)
plt.show()