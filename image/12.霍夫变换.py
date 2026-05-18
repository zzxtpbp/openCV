import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
#线检测
# img=cv.imread("img.jpg",0)
# edges=cv.Canny(img,50,150)
# plt.imshow(edges,cmap=plt.cm.gray)
# lines=cv.HoughLines(edges,0.8,np.pi/180,150)
# img_color=cv.cvtColor(img,cv.COLOR_GRAY2BGR)
# for line in lines:
#     rho,theta=line[0]
#     a=np.cos(theta)
#     b=np.sin(theta)
#     x0=a*rho
#     y0=b*rho
#     x1=int(x0+1000*(-b))
#     y1=int(y0+1000*(a))
#     x2=int(x0-1000*(-b))
#     y2=int(y0-1000*(a))
#     cv.line(img,(x1,y1),(x2,y2),(0,255,0))
# cv.imshow("Result",img)
# plt.xticks([]),plt.yticks([])
# plt.show()
#圆检测
star=cv.imread("yuan.jpg")
gray_img=cv.cvtColor(star,cv.COLOR_BGR2GRAY)
img=cv.medianBlur(gray_img,7)
plt.imshow(img,cmap=plt.cm.gray)
circles=cv.HoughCircles(img,cv.HOUGH_GRADIENT,1,200,param1=100,param2=30,minRadius=0,maxRadius=200)
for i in circles[0,:]:
    x=int(i[0])
    y=int(i[1])
    r=int(i[2])
    cv.circle(star,(x,y),2,(0,255,0),2)
    cv.circle(star,(x,y),r,(0,0,255),3)
plt.figure(figsize=(10,8),dpi=100)
plt.imshow(star[:,:,::-1])
plt.title("霍夫变换圆检测")
plt.xticks([]),plt.yticks([])
plt.show()