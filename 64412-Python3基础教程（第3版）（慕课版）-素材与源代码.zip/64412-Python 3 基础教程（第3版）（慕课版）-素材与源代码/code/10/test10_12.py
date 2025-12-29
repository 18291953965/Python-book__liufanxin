# test10_12.py：“伪私有”属性和方法
class test:
    data = 100
    __data2 = 200
    def add(a, b):
        return a + b
    def __sub(a, b):
        return a - b
print(test.data)  # 访问普通属性
print(test.add(2, 3))  # 访问普通方法
print(test._test__data2)  # 访问“伪私有”属性
print(test._test__sub(2, 3))  # 访问“伪私有”方法
print(dir(test))
print(test.__data2)  # 访问“伪私有”属性，出错，属性不存在
