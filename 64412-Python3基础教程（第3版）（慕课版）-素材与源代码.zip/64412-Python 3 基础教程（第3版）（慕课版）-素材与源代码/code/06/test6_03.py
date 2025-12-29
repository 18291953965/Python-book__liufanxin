# test6_03.py：使用必须赋值传递的参数
def add(a, *b, c):  # 参数c必须赋值传递
    s = a + c
    for x in b:
        s += x
    return s


print(add(1, 2, c=3))  # 形参c使用赋值传递
print(add(1, c=3))  # 带星号的参数可以省略
print(add(1, 2, 3))  # 形参c未使用赋值传递，出错
