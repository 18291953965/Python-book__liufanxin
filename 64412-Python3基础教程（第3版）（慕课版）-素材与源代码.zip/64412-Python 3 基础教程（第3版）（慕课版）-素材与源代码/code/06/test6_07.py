# test6_07.py：测试变量作用域
a = 10  # 赋值，创建全局变量


def show():
    a = 100  # 赋值，创建本地变量
    print('in show(): a =', a)  # 输出本地变量a


show()
print('全局变量: a =', a)  # 输出全局变量变量a
