# test10_17.py：扩展子类
class super_class:  # 定义超类
    data1 = 10
    data2 = 20

    def show1(self):
        print('在超类的show1()方法中的输出')

    def show2(self):
        print('在超类的show2()方法中的输出')


class sub(super_class):  # 定义子类
    data1 = 100  # 覆盖超类的同名属性

    def show1(self):  # 重载超类的同名方法
        print('在子类的show1()方法中的输出')


print([x for x in dir(sub) if not x.startswith('__')])  # 显示子类的非内置属性
x = sub()  # 创建子类实例对象
print(x.data1, x.data2)  # data1是子类自定义的属性，data2是继承的属
x.show1()  # 调用子类自定义的方法
x.show2()  # 调用继承的方法
