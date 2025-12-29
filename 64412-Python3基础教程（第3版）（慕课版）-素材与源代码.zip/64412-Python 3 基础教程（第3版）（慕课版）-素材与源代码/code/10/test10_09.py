# test10_09.py：对象属性的动态性
from test10_04 import test  # 导入类
x = test(100)  # 创建实例对象，初始化私有属性sdata
test.data2 = "abc"  # 赋值，为类对象添加属性
x.data3 = [1, 2]  # 赋值，为实例对象添加属性
print(test.data2, x.data2, x.data3)  # 访问属性
print(dir(test))  # 查看类对象属性列表
print(dir(x))
