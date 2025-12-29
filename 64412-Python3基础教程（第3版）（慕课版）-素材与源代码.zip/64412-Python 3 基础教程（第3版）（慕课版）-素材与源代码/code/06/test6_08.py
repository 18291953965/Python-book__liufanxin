# test6_08.py：文件作用域
a = 10  # a是全局变量


def add(b):  # 参数b是函数add()内的本地变量
    c = a+b  # c是函数add()内的本地变量，a是函数add()外部的全局变量
    return c


print(add(5))  # 调用函数
