# test6_13.py：使用nonlocal语句
def test():
    a = 10  # 创建test()的本地变量a

    def show():
        nonlocal a  # 声明a是test()的本地变量
        a = 100  # 创建show()的本地变量a
        print('in show(),a =', a)  # 使用test()的本地变量a
    show()
    print('in test(),a =', a)  # 使用test()的本地变量a


test()
