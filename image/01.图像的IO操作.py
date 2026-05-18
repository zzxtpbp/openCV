import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
#读取图像
# img = cv.imread('test1.jpg',1)
img = cv.imread("test1.jpg",0)
# opencv展示图像
# 显示图像
# cv.imshow('image',img)
# cv.waitKey(0)
# cv.destroyAllWindows()
# # matplotlib中展示
# plt.imshow(img[:,:,::-1])
plt.imshow(img,cmap=plt.cm.gray)
plt.show()

#保存图像
cv.imwrite("zipai.png",img)