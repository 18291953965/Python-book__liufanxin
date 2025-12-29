# test10_08.py：使用对象的私有属性
from test10_04 import test  # 导入类

x = test(100)  # 创建实例对象，初始化私有属性sdata
print(x.sdata)  # 访问实例对象的私有属性
x.pdata = 200  # 创建私有属性
print(x.pdata)  # 访问私有属性
