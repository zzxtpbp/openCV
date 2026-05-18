import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
img1=cv.imread('yuan.jpg')
#均值滤波
# dog=cv.blur(img1,(5,5))
# plt.imshow(dog[:,:,::-1])
# plt.show()
#高斯滤波
# img=cv.GaussianBlur(dog,(5,5),0)
# cv.imshow('dog',img)
# cv.waitKey(0)
# cv.destroyAllWindows()
#中值滤波
img=cv.medianBlur(img1,5)
plt.figure(figsize=(10,8),dpi=100)
plt.subplot(121),plt.imshow(img1[:,:,::-1]),plt.title('Original')
plt.xticks([]),plt.yticks([])
plt.subplot(122),plt.imshow(img[:,:,::-1]),plt.title('Blur')
plt.xticks([]),plt.yticks([])
plt.show()