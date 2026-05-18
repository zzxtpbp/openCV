import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
img=cv.imread("test4.jpg",0)
#绘制直方图
# plt.imshow(img,cmap=plt.cm.gray)
# histr=cv.calcHist([img],[0],None,[256],[0,256])
# plt.figure(figsize=(10,6),dpi=100)
# plt.plot(histr)
# plt.grid()
# plt.show()
#掩膜的应用
# plt.imshow(img,cmap=plt.cm.gray)
# mask=np.zeros(img.shape[:2],np.uint8)
# mask[400:650,200:500]=1
# # plt.imshow(mask,cmap=plt.cm.gray)
# mask_img=cv.bitwise_and(img,img,mask=mask)
# # plt.imshow(mask_img,cmap=plt.cm.gray)
# mask_hist=cv.calcHist([img],[0],mask,[256],[0,256])
# plt.plot(mask_hist)
# plt.show()
#直方图均衡化
# dst=cv.equalizeHist(img)
# plt.imshow(dst,cmap=plt.cm.gray)
# plt.show()
#自适应均衡化
cl=cv.createCLAHE(2.0,(8,8))
clahe=cl.apply(img)
plt.imshow(clahe,cmap=plt.cm.gray)
plt.show()