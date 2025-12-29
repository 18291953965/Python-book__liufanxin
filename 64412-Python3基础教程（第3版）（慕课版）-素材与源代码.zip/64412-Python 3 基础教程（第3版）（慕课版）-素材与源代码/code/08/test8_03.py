# test8_03.py：
import random  # 导入模块
random.seed()  # 设置随机数种子
for n in range(5):  # 循环5次
    print(random.randint(1, 10))  # 输出一个[1,10]范围内的整数
