# test10_22.py：调用模块中的类
import test10_21

x = test10_21.test()  # 调用类对象创建实例对象
print(x.data1)  # 访问类的共享属性data1
x.data1 = "Python"  # 为data1赋值，为实例对象创建私有属性
x.set(200)  # 调用类方法设置属性值
x.show()  # 调用类方法显示属性值
