# test10_10.py：通过类对象访问方法
class test:
    def add(a, b):
        return a + b  # 定义方法，完成加法
    def add2(self, a, b):
        return a + b  # 定义方法，完成加法


print(test.add(2, 3))  # 通过类对象调用方法
print(test.add2(2, 3, 4))  # 通过类对象调用方法，此时参数self的值为2
x = test()  # 创建实例对象
print(x.add2(2, 3))  # 通过实例对象完成加法
print(x.add(2, 3))  # 出错，输出信息显示函数接收到3个参数