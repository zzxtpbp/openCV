import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
#1创建一个空白的图像
img = np.zeros((512,512,3), np.uint8)
#2绘制图形
cv.line(img,(0,0),(511,511),(255,0,0),5)
cv.rectangle(img,(384,0),(510,128),(0,255,0),5)
cv.circle(img,(384,0),64,(0,0,255),-1)
font = cv.FONT_HERSHEY_SIMPLEX
cv.putText(img,"Hello",(100,150),font,5,(255,255,255),5)
#图像展示
plt.imshow(img[:,:,::-1])
plt.title('匹配结果'),plt.xticks([]),plt.yticks([]),
plt.show()