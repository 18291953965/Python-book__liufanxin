# test6_04.py：在函数内部定义函数
def add(a, b):
    def getsum(x):  # 在函数内部定义函数，其作用是将字符串转换为Unicode码求和
        s = 0
        for n in x:
            s += ord(n)
        return s
    return getsum(a)+getsum(b)  # 调用内部定义的函数getsum()


print(add('12', '34'))  # 调用函数
