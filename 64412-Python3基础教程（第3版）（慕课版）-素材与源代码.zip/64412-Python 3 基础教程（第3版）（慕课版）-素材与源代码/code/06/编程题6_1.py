# test6_26.py：编程题1
# 1．定义一个lambda函数，从键盘输入3个整数，输出其中的最大值。
def f(a, b, c):
    return max(a, b, c)


x = eval(input("请输入第1个整数："))
y = eval(input("请输入第2个整数："))
z = eval(input("请输入第3个整数："))
print("其中的最整数为：", f(x, y, z))
