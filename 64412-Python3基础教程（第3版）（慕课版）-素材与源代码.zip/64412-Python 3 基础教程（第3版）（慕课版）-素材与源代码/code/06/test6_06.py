# test6_06.py：用def定义的函数来创建列表
def add(a, b):  # 定义求和函数
    return a+b


def fac(n):  # 定义求阶乘函数
    if n == 0:
        return 1
    else:
        return n*fac(n-1)


d = [add, fac]  # 建立函数列表
print(d[0](1, 2))  # 调用求和函数
print(d[1](5))  # 调用求阶乘函数
d = (add, fac)  # 建立包含函数列表的元组对象
print(d[0](2, 3))  # 调用求和函数
print(d[1](5))  # 调用求阶乘函数
d = {'求和': add, '求阶乘': fac}  # 用函数add()和fac()建立函数映射
print(d['求和'](1, 2))  # 调用求和函数
print(d['求阶乘'](5))  # 调用求阶乘函数
