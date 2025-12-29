# test10_07.py：使用对象共享属性
from test10_04 import test  # 导入类

x = test(50)  # 创建实例对象
y = test(30)  # 创建实例对象
print(x.data, y.data)  # 访问共享属性

test.data = 200  # 通过类对象修改共享属性
print(x.data, y.data)
test.data = 300
print(x.data, y.data, test.data)  # 此时访问的都是共享属性值
x.data = "abc"  # 此时为x创建私有属性data
print(x.data, y.data, test.data)  # x.data访问的是x的私有属性data

test.data = 400
print(x.data, y.data, test.data)
del x.data  # 此时删除x的私有属性data
print(x.data)  # x.data访问类对象的共享属性
