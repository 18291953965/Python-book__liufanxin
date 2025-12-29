# test5_08.py
a = 2
b = 3
x = a if a < b else b  # a<b结果为True，将a的值2赋值给x
print(x)  # 输出2
x = a if a > b else b  # a>b结果为False，将b的值3赋值给x
print(x)  # 输出3
