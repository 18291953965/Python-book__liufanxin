# test10_20.py：调用超类的初始化函数
class test:  # 定义超类
    def __init__(self, a):
        self.super_data = a


class sub(test):  # 定义子类
    def __init__(self, a, b):  # 定义子类的初始化函数
        self.sub_data = a
        super().__init__(b)  # 调用超类的初始化函数


x = sub(10, 20)  # 创建子类实例对象
print(x.super_data)  # 访问继承的属性
print(x.sub_data)  # 访问自定义属性
