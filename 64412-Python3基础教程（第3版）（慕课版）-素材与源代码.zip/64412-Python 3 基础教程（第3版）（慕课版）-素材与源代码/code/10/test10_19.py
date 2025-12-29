# test10_19.py：多重继承
class super1:  # 定义超类1
    data1 = 10
    data2 = 20

    def show1(self):
        print('在超类super1的show1()方法中的输出')

    def show2(self):
        print('在超类super1的show2()方法中的输出')


class super2:  # 定义超类2
    data2 = 300
    data3 = 400

    def show2(self):
        print('在超类super2的show2()方法中的输出')

    def show3(self):
        print('在超类super2的show3()方法中的输出')


class sub(super1, super2):
    pass  # 定义空的子类


print([x for x in dir(sub) if not x.startswith('__')])  # 显示子类的非内置属性
x = sub()  # 创建子类的实例对象
print(x.data1, x.data2, x.data3)  # 访问继承的属性
x.show1()  # 调用继承的方法
x.show2()  # 调用继承的方法
x.show3()  # 调用继承的方法
