# test10_18.py：在子类中访问超类的类对象
class super_class:  # 定义超类
    data1 = 10
    data2 = 20

    def show1(self):
        print('self.data1 =', self.data1)

    def show2(self):
        print('self.data2 =', self.data2)


class sub(super_class):  # 定义子类
    data1 = 100

    def show(self):        
        super_class.show1(self)  # 调用超类的方法
        super().show2()  # 调用超类的方法


x = sub()
x.show1()
x.show()
