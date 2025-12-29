# test10_16.py：简单继承
class super_class:  # 定义超类
    data = 100
    __data2 = 200

    def showinfo(self):
        print('超类showinfo()方法中的输出信息')

    def __showinfo(self):
        print('超类__showinfo()方法中的输出信息')


class sub_class(super_class):
    pass  # 定义空的子类，pass表示空操作


super = dir(super_class)  # 获得超类的属性和方法列表
sub = dir(sub_class)  # 获得子类的属性和方法列表
print(super == sub)  # True，说明超类和子类拥有的属性和方法相同
print(sub_class.data)  # 访问继承的属性
print(sub_class._super_class__data2)  # 访问继承的属性
x = sub_class()  # 创建子类的实例对象
x.showinfo()  # 调用继承的方法
x._super_class__showinfo()  # 调用继承的方法
