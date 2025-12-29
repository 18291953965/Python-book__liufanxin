# test9_03.py
import cv2
import math
import numpy as np
i1 = cv2.imread('test9_03.png')  # 读取图像到NumPy数组
y1 = 320
x1 = 240
for y in range(640):  # 对图像数组执行操作
    for x in range(480):
        if math.fabs(math.sqrt((x-x1)*(x-x1)+(y-y1)*(y-y1))) > 150:
            i1[x, y] = i1[x, y]*0.7  # 像素值修改为原来的50%
cv2.imshow('pic', i1)  # 显示图像
cv2.waitKey()  # 按任意键结束程序
