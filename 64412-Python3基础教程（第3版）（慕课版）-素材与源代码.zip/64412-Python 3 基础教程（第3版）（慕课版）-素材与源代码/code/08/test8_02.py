# test8_02.py：生成随机验证码
from random import *  # 从random库导入函数


def getRandomChar():  # 定义获得随机字符的函数
    num = str(randint(0, 9))  # 获得随机数字
    lower = chr(randint(97, 122))  # 获得随机小写字母
    upper = chr(randint(65, 90))  # 获得随机大写字母
    char = choice([num, lower, upper])  # 从序列中随机选择
    return char


for m in range(5):  # 输出5个字符串
    s = ""
    for n in range(5):  # 生成长度为5的随机字符串
        s += getRandomChar()
    print(s)
