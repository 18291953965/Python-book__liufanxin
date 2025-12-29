# test10_14.py：静态方法
class test:
    @staticmethod  # 声明下面的add()为静态方法
    def add(a, b):
        return a + b


print(test.add(2, 3))  # 通过类对象调用静态方法
x = test()  # 创建实例对象
print(x.add(3, 5))  # 通过实例对象调用静态方法
