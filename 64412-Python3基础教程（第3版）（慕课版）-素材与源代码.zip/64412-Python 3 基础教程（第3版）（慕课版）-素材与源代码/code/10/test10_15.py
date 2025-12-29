# test10_15.py：用类表示圆和椭圆
class circle:  # 定义超类
    PI = 3.14

    def __init__(self, name, r):  # 初始化实例对象
        self.r = r
        self.name = name

    def getArea(self):  # 计算面积
        return self.PI*self.r*self.r

    def __str__(self):  # 将实例对象转换为字符串
        return '%s，面积：%s' % (self.name, self.getArea())


class ellipse (circle):  # 定义子类
    def __init__(self, name, r, r2):
        super().__init__(name, r)  # 调用超类初始化方法
        self.r2 = r2

    def getArea(self):
        return self.PI*self.r*self.r2


a = circle('圆', 2)  # 创建超类实例对象
b = ellipse('椭圆', 2, 3)  # 创建子类实例对象
print(a)  # 输出超类实例对象
print(b)  # 输出子类实例对象
