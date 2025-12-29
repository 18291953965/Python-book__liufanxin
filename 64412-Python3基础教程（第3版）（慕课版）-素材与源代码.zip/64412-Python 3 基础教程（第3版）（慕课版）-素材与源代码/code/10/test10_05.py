# test10_05.py：使用类
from test10_04 import test  # 导入类，此时会执行类的所有代码
x = test(50)  # 创建实例对象
print(x.data)  # 访问共享属性
x.showData()  # 访问方法属性
