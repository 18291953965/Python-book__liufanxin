# test10_13.py：对象的初始化
class test:
    def __init__(self, value):  # 定义对象初始化方法
        self.data = value  # 为实例对象创建私有属性
        print("实例对象初始化完毕")
x = test(100)  # 调用类对象创建实例对象，自动调用初始化方
print(x.data)  # 输出实例对象已初始化的属性
