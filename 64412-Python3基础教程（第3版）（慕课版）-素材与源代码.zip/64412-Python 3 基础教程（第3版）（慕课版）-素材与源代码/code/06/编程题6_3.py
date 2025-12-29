# test6_28.py：编程题3
# 定义一个函数列表，列表包含3个函数，分别用于完成两个整数的加法、减法和乘法运算。
# 从键盘输入2个数，调用列表中的函数完成加法、减法和乘法运算。
def fadd(x, y):
    return x+y


def fsub(x, y):
    return x-y


def fmul(x, y):
    return x*y


op = [fadd, fsub, fmul]
c = ['+', '-', '*']
a, b = eval(input('请输入两个数：'))
for n in range(3):
    print(a, c[n], b, '=', op[n](a, b))
