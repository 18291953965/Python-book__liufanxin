# test6_12.py：使用函数内部的本地变量
def test():
    a = 10  # 创建test()的本地变量a

    def show():
        a = 100  # 创建show()的本地变量a
        print('in show(),a =', a)  # 使用test()的本地变量a
    show()
    print('in test(),a =', a)  # 使用test()的本地变量a


test()
