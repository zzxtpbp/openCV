import cv2

# 打印 OpenCV 版本
print("OpenCV 版本:", cv2.__version__)

# 读取图片（如果和文件同目录，直接写文件名即可）
img = cv2.imread("test.jpg")

if img is not None:
    cv2.imshow("OpenCV 测试窗口", img)
    cv2.waitKey(0)  # 按任意键关闭窗口
    cv2.destroyAllWindows()
else:
    print("图片读取失败，请检查文件路径！")
