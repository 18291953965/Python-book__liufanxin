# test10_04.py：定义类
class test:
    data = 100  # 初始化共享属性
    def __init__(self, value):
        self.sdata = value  # 初始化私有属性
    def showData(self):
        print('私有属性sdata=', self.sdata)  # 打印私有属性
    print('已完成类的定义')