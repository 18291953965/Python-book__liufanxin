# test9_04.py
import cv2
import numpy
img = numpy.zeros((256, 256))  # 创建黑色图像
r = 0
while True:
    img[r, :] = 255  # r行设置为白色
    img[255-r, :] = 255  # 255-r行设置为白色
    img[:, r] = 255  # r列设置为白色
    img[:, 255-r] = 255  # 255-r列设置为白色
    cv2.imshow('img', img)
    key = cv2.waitKey(100)  # 延迟0.1秒
    r += 1
    if r == 128:
        img[:, :] = 0  # 重置图像为黑色
        r = 0
    if key == 27:
        break  # 按【Esc】键结束
